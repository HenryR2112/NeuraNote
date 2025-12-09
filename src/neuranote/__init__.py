"""
NeuraNote - AI-powered note synthesis system (Basic Version)
"""

__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

from neuranote.config.settings import settings
from neuranote.core.course_manager import CourseManager
from neuranote.core.session_processor import SessionProcessor

__all__ = [
    "settings",
    "CourseManager",
    "SessionProcessor",
]