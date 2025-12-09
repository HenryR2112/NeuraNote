"""
Default configurations and templates
"""

SYSTEM_CONFIG = {
    "version": "1.0",
    "llm": {
        "default_provider": "openai",
        "models": {
            "session_synthesis": "gpt-4",
            "topic_manager": "gpt-3.5-turbo",
            "week_synthesis": "gpt-4",
            "quarter_synthesis": "gpt-4",
            "exam_generation": "gpt-4",
        },
        "temperature": 0.7,
        "max_tokens": 4000,
    },
    "file_handling": {
        "allowed_extensions": [".txt", ".pdf", ".md", ".docx", ".pptx"],
        "max_file_size_mb": 50,
        "auto_backup": True,
    },
    "defaults": {
        "difficulty": 5,
        "exam_type": "mixed",
        "auto_finalize_weeks": False,
    },
}

COURSE_META_TEMPLATE = {
    "course_name": "",
    "created": "",
    "last_modified": "",
    "active": True,
    "current_quarter": "Q1-Unknown",
    "quarters": {},
    "statistics": {
        "total_sessions": 0,
        "sessions_processed": 0,
        "topics_count": 0,
        "quizzes_generated": 0,
        "exams_generated": 0,
    },
    "llm_settings": {
        "temperature": 0.7,
        "max_tokens": 4000,
    },
}

USER_NOTES_TEMPLATE = """# Session: {session_name}
# Date: {date}
# Course: {course_name}

## Lecture Topic

### Key Points

### Questions & Confusions

### Examples & Applications

### Summary

---
*Use this space for your handwritten or typed notes during lecture*
"""

SESSION_PROMPT_TEMPLATE = """You are a helpful teaching assistant synthesizing student notes with source material.

STUDENT NOTES:
{user_notes}

SOURCE MATERIAL:
{source_content}

TASK: Create comprehensive, study-ready notes by:
1. Using the student's notes as the core structure
2. Filling in gaps and clarifying ambiguities
3. Adding critical context from the source material
4. Highlighting definitions, formulas, and key concepts
5. Maintaining the student's original emphasis and style

OUTPUT FORMAT:
- Use clear headings and bullet points
- Include sections for: Overview, Core Concepts, Detailed Explanations, Examples, Summary
- Mark key terms in **bold**
- Include [PREREQUISITE] and [ADVANCED] tags where appropriate
- End with 3-5 review questions

Synthesized Notes:
"""

EXAM_GENERATION_PROMPT = """Generate a comprehensive exam with the following specifications:

DIFFICULTY LEVEL: {difficulty}/10
- {difficulty_description}

QUESTION TYPES: {question_types}

CONTENT SCOPE:
{content_scope}

INSTRUCTIONS:
1. Create {num_questions} questions at the specified difficulty level
2. Include a mix of conceptual understanding and application
3. For multiple choice: 4 plausible options, clear correct answer
4. For short answer: specify expected key points
5. For essays: provide detailed rubric
6. Include point values for each question

OUTPUT FORMAT:
{exam_format}

Begin the exam:
"""