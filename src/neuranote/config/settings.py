import os
from pathlib import Path
from dataclasses import dataclass

@dataclass
class Settings:
    data_dir: Path = Path.home() / "Documents" / "NeuraNote"
    courses_dir: Path = None
    
    def __post_init__(self):
        if self.courses_dir is None:
            self.courses_dir = self.data_dir / "Classes"
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.courses_dir.mkdir(parents=True, exist_ok=True)

settings = Settings()