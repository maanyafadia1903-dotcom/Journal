# Personal Journal CLI

A terminal-based journaling application built in Python, demonstrating advanced language features through a practical project.

## Features

- Add journal entries with mood tags and keyword tags
- Search entries by keyword or tag
- Filter entries by mood
- View statistics: word frequency, mood trends, average word count
- Export all entries to a formatted text file (runs in a background thread)
- Random writing prompt generator
- Undo last added entry
- Persistent storage via JSON
- Activity logging to `journal.log`

## Project Structure

```
MyProjectAdvPy/
├── main.py          # CLI entry point and menu loop
├── models.py        # Entry dataclass with serialization
├── storage.py       # JSON load/save with error handling
├── manager.py       # JournalManager — core business logic
├── analyser.py      # Analyser — statistics and word analysis
├── decorators.py    # Reusable decorators: log_call, timing, retry
├── exporter.py      # Background file export using threading
├── prompts.py       # Random writing prompt generator
└── journal.log      # Auto-created on first run
```

## Python Concepts Demonstrated

| Concept | Where used |
|---|---|
| Dataclasses, `__post_init__` | `models.py` |
| `to_dict` / `from_dict` serialization | `models.py` |
| Context managers (`with open`) | `storage.py` |
| Custom exceptions | `storage.py` |
| `*args` / `**kwargs` | `manager.py`, `decorators.py` |
| Generators (`yield`) | `manager.py`, `prompts.py` |
| Decorators (`functools.wraps`) | `decorators.py` |
| `collections.Counter` | `analyser.py` |
| `itertools.chain` | `analyser.py` |
| `lambda` in sorting | `analyser.py` |
| `threading.Thread` | `exporter.py` |
| `multiprocessing.Pool` | `exporter.py` |
| Shallow copy / Deep copy | `main.py` |
| `logging` module | `main.py`, `decorators.py` |
| Sets, generators, type hints | throughout |

## Requirements

Python 3.10 or higher. No external libraries — standard library only.

## Setup

Clone the repository and run directly:

```bash
git clone https://github.com/your-username/MyProjectAdvPy.git
cd MyProjectAdvPy
python main.py
```

If running as part of a package (e.g. inside `Advanced_PY/MyProjectAdvPy/`), ensure the parent directory is in your Python path:

```bash
# From the Advanced_PY parent directory
python -m MyProjectAdvPy.main
```

## Usage

On launch, a numbered menu is displayed:

```
1. Add new entry
2. List all entries
3. Search entries
4. Filter by mood
5. Show statistics
6. Export to file (background)
7. Writing prompt
8. Undo last entry
9. View recent entries
0. Exit
```

Entries are saved automatically to `journal.json` after every add or undo operation.

## Data Format

Entries are stored in `journal.json` as a list of objects:

```json
[
  {
    "id": 1,
    "text": "Had a productive day.",
    "mood": "focused",
    "tags": ["work", "productivity"],
    "timestamp": "2025-05-09 14:32:00",
    "word_count": 5
  }
]
```

## Logging

All significant actions (entry added, undo, function calls via `@log_call`) are written to `journal.log` with timestamps. The file is created automatically on first run.

## Author

Built as an advanced Python project to demonstrate real-world usage of the Python standard library.
