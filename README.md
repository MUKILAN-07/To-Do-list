# To-Do List CLI

A simple command-line to-do list that saves tasks to a local `tasks.json` file, so your list persists between runs.

## Requirements
- Python 3.7+

## Usage

```bash
python todo.py add "Buy groceries"
python todo.py list
python todo.py done 1
python todo.py delete 1
python todo.py help
```

## What you'll learn
- Reading/writing JSON files (persistence)
- Basic CLI argument parsing with `sys.argv`
- CRUD operations (Create, Read, Update, Delete)
- Working with dates via `datetime`

## Ideas to extend it
- Add due dates and sort by them
- Add priority levels (high/medium/low)
- Add categories/tags and filter by tag
- Rewrite using `argparse` for nicer command parsing
- Turn it into a Flask web app (see project 5 for a starting point)
