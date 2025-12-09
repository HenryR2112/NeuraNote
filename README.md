# NeuraNote - Intelligent Note Synthesis System

[![Python Version](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

> Transform your lecture notes into comprehensive study materials using AI-powered synthesis.

##  Features

- **Smart Session Synthesis**: Combine your notes with lecture transcripts/textbooks
- **Hierarchical Organization**: Sessions → Weeks → Quarters → Master synthesis
- **Automatic Topic Bank**: Extracts and organizes concepts for spaced repetition
- **Exam Generation**: Create custom exams with configurable difficulty (1-10)
- **Quiz Creation**: Generate practice quizzes from any scope
- **Cross-Reference Intelligence**: Automatically links related concepts

##  Quick Start

```bash
# Install NeuraNote
pip install neuranote

# Or install from source
git clone https://github.com/yourusername/neuranote.git
cd neuranote
pip install -e .

# Create your first course
neuranote create_course "Physics-101"

# Start taking notes!
