from pathlib import Path

def validate_course_name(name: str) -> bool:
    """Validate course name"""
    if not name or len(name.strip()) < 2:
        return False
    if any(c in name for c in r'<>:"/\|?*'):
        return False
    return True

def validate_session_name(name: str) -> bool:
    """Validate session name"""
    if not name or len(name.strip()) < 2:
        return False
    return True