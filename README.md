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

📋 Basic Workflow
Create a course: neuranote create_course "Course-Name"

Start a session: neuranote new_session "Lecture Topic"

Take notes: Edit user_notes.md in the session folder

Add source material: Add transcript/slides to the same folder

Synthesize: neuranote sync_session

Review: Get session_complete.md with AI-enhanced notes

Generate exams: neuranote generate_exam --difficulty 7 --key

🛠️ Commands
Command	Description
create_course <name>	Create a new course structure
new_session <topic>	Start a new lecture session
sync_session	Process notes with source material
finalize_week	Create weekly summary
finalize_quarter	Create quarter master document
generate_quiz	Create practice quizzes
generate_exam	Generate formal exams with answer keys
🔧 Configuration
Create a .env file in your project root:

bash
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here
NEURANOTE_DATA_DIR=~/Documents/NeuraNote
📁 Project Structure
text
Classes/
└── Course-Name/
    ├── topics/           # Global concept bank
    ├── quarters/         # Organized by academic term
    ├── exams/           # Generated assessments
    └── .course_meta.json # Course metadata
🤝 Contributing
Contributions are welcome! Please read our Contributing Guidelines.

📄 License
MIT License - see LICENSE for details.

🙏 Acknowledgments
Built with ❤️ for students and lifelong learners

Inspired by Zettelkasten, Cornell Note-taking, and spaced repetition

Powered by modern LLMs and AI technologies
