
from pathlib import Path

# Main project folders
folders = [
    "documents",
    "vector_store",
    "tests"
]

# Project files
files = [
    "app.py",
    "document_loader.py",
    "vector_store.py",
    "rag_pipeline.py",
    "prompt.py",
    "requirements.txt",
    "README.md",
    ".env",
    ".gitignore",
    "tests/test_questions.csv"
]

# Create folders
for folder in folders:
    Path(folder).mkdir(parents=True, exist_ok=True)

# Create empty files without overwriting existing files
for file in files:
    path = Path(file)
    path.parent.mkdir(parents=True, exist_ok=True)

    if not path.exists():
        path.touch()

print("Project structure created successfully!")

print("\nYour project structure:")
for path in sorted(Path(".").rglob("*")):
    if ".venv" not in path.parts and "__pycache__" not in path.parts:
        print(path)
