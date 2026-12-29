# Task Tracker CLI

A small Python command-line application for managing a temporary to-do list. It lets a user add tasks, view them, and mark them as complete. Tasks are stored in memory and reset when the program exits.

## Requirements

- Python 3.8 or later

## Run

```bash
python task_tracker/task_tracker.py
```

## Run tests

```bash
python -m unittest discover -s task_tracker -p "test_*.py"
```

## Features

- Add tasks with input validation
- List tasks and show completion status
- Mark a task as complete
- Unit tests for the core task operations
