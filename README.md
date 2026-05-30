# Week 1 AI Assignment

## Overview

This project contains two small Python scripts for a Week 1 AI assignment:

- `main.py`: A command-line student assistant that loads study tips and motivation quotes from `tips.json`, lets the user choose actions, and saves results to `output.txt`.
- `api_task.py`: A simple API task that fetches and displays a random cat fact from `https://catfact.ninja/fact`.

## Files

- `README.md` - this file.
- `main.py` - main CLI application.
- `api_task.py` - API demo for fetching a random cat fact.
- `tips.json` - required data file containing tips and quotes for `main.py`.
- `output.txt` - generated output log file created by `main.py`.
- `report.pdf` - assignment report file.
- `screenshots/` - screenshot assets.
- `assets/` - additional project assets.

## Requirements

- Python 3.x
- `requests` library for `api_task.py`

## Installation

1. Install Python 3 if it is not already installed.
2. Install the required package:

```bash
pip install requests
```

## Usage

Run the student assistant:

```bash
python main.py
```

The app will prompt for your name and show a menu to:

1. Generate study tips
2. Generate a motivation quote
3. Display the current date and time
4. Exit

Run the API demo:

```bash
python api_task.py
```

## Notes

- `main.py` expects `tips.json` to exist in the same folder.
- `output.txt` is appended each time a selection is made, so previous results are preserved.
- `api_task.py` requires an internet connection to fetch data from the API.
