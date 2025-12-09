import json
import shutil
from datetime import datetime
from pathlib import Path
from typing import Dict, Any

def read_json(filepath: Path) -> Dict[str, Any]:
    """Read JSON file"""
    if not filepath.exists():
        return {}
    with open(filepath, 'r') as f:
        return json.load(f)

def write_json(filepath: Path, data: Dict[str, Any]):
    """Write JSON file"""
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)

def get_current_date() -> str:
    """Get current date in YYYY-MM-DD format"""
    return datetime.now().strftime("%Y-%m-%d")

def sanitize_name(name: str) -> str:
    """Sanitize folder/file names"""
    return name.lower().replace(' ', '-').replace('_', '-')[:50]

def ensure_data_dir():
    pass