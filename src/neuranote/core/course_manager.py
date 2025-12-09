import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional

from neuranote.config.settings import settings
from neuranote.utils.file_utils import read_json, write_json, get_current_date, sanitize_name

class CourseManager:
    def __init__(self):
        self.courses_dir = settings.courses_dir
        
    def create_course(self, course_name: str) -> Path:
        """Create a new course directory structure"""
        sanitized_name = sanitize_name(course_name)
        course_path = self.courses_dir / sanitized_name
        
        if course_path.exists():
            raise ValueError(f"Course '{course_name}' already exists")
        
        # Create directory structure
        (course_path / "topics").mkdir(parents=True, exist_ok=True)
        (course_path / "quarters" / "Q1" / "weeks" / "W01" / "sessions").mkdir(parents=True, exist_ok=True)
        (course_path / "exams" / "generated").mkdir(parents=True, exist_ok=True)
        (course_path / "quizzes" / "generated").mkdir(parents=True, exist_ok=True)
        
        # Create course metadata
        course_meta = {
            "course_name": course_name,
            "created": get_current_date(),
            "last_modified": get_current_date(),
            "current_quarter": "Q1",
            "quarters": {
                "Q1": {
                    "status": "active",
                    "start_date": get_current_date(),
                    "weeks_completed": 0,
                    "finalized": False
                }
            },
            "statistics": {
                "total_sessions": 0,
                "sessions_processed": 0,
                "topics_count": 0
            }
        }
        
        write_json(course_path / ".course_meta.json", course_meta)
        
        # Create quarter metadata
        quarter_meta = {
            "quarter_name": "Q1",
            "weeks": {
                "W01": {
                    "sessions_count": 0,
                    "sessions_processed": 0,
                    "synthesized": False
                }
            }
        }
        
        write_json(course_path / "quarters" / "Q1" / "quarter_meta.json", quarter_meta)
        
        return course_path
    
    def get_current_course(self) -> Optional[Path]:
        """Get the current course path (based on CWD)"""
        cwd = Path.cwd()
        
        # Walk up the directory tree to find a course
        while cwd != cwd.parent:
            if (cwd / ".course_meta.json").exists():
                return cwd
            cwd = cwd.parent
        
        # Check if we're in the courses directory
        if "Classes" in str(cwd):
            for item in cwd.iterdir():
                if item.is_dir() and (item / ".course_meta.json").exists():
                    return item
        
        return None
    
    def create_session(self, session_name: str) -> Path:
        """Create a new session folder"""
        course_path = self.get_current_course()
        if not course_path:
            raise ValueError("Not in a course directory. Run 'cd <course-name>' first.")
        
        # Get current quarter
        course_meta = read_json(course_path / ".course_meta.json")
        current_quarter = course_meta.get("current_quarter", "Q1")
        
        # Get current week (simplified - always W01 for basic version)
        current_week = "W01"
        
        # Create session folder name
        date_str = get_current_date()
        sanitized_session = sanitize_name(session_name)
        session_folder_name = f"{date_str}-{sanitized_session}"
        
        # Create session path
        session_path = (
            course_path / "quarters" / current_quarter / 
            "weeks" / current_week / "sessions" / session_folder_name
        )
        session_path.mkdir(parents=True, exist_ok=True)
        
        # Create user_notes.md template
        notes_template = f"""# Session: {session_name}
# Date: {date_str}
# Course: {course_path.name}

## Lecture Topic

### Key Points

### Questions & Confusions

### Examples & Applications

### Summary

---
*Use this space for your handwritten or typed notes during lecture*
*Add source material (transcript.txt or slides.pdf) to this folder*
*Then run 'neuranote sync_session'*
"""
        
        with open(session_path / "user_notes.md", 'w') as f:
            f.write(notes_template)
        
        # Create session ready flag
        with open(session_path / ".session_ready", 'w') as f:
            f.write("0")
        
        # Update course metadata
        course_meta["statistics"]["total_sessions"] += 1
        write_json(course_path / ".course_meta.json", course_meta)
        
        # Update week metadata
        week_meta_path = course_path / "quarters" / current_quarter / "weeks" / current_week / "week_meta.json"
        week_meta = read_json(week_meta_path)
        if "sessions" not in week_meta:
            week_meta["sessions"] = []
        
        week_meta["sessions"].append({
            "name": session_name,
            "folder": session_folder_name,
            "date": date_str,
            "ready": False
        })
        
        write_json(week_meta_path, week_meta)
        
        return session_path
    
    def get_course_status(self) -> Dict[str, Any]:
        """Get status of current course"""
        course_path = self.get_current_course()
        if not course_path:
            raise ValueError("Not in a course directory")
        
        course_meta = read_json(course_path / ".course_meta.json")
        
        return {
            "course_name": course_meta["course_name"],
            "current_quarter": course_meta["current_quarter"],
            "total_sessions": course_meta["statistics"]["total_sessions"],
            "processed_sessions": course_meta["statistics"]["sessions_processed"],
            "topics_count": course_meta["statistics"]["topics_count"],
            "weeks_synthesized": 0,  # Placeholder for now
            "total_weeks": 1,  # Placeholder for now
            "recent_sessions": []  # Placeholder for now
        }