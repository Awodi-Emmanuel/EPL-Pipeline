# Python ETL Pipeline Simulator

##  Description
This project demonstrates a simple **ETL (Extract, Transform, Load)** pipeline using Python.  
It fetches data from a public API, cleans and filters it, then stores it in a local **SQLite database**.

---

## Features
- **Extract**: Fetch data from [JSONPlaceholder API](https://jsonplaceholder.typicode.com/posts).
- **Transform**: 
  - Deep copy original data.
  - Filter posts by `userId`.
  - Clean titles (capitalize) and remove extra spaces/newlines in body text.
- **Load**: Save processed data into a local SQLite database (`database.db`).

---

## Requirements
- Python 3.x
- Virtual environment (`venv`)
- Libraries: `requests`, `sqlite3` (built-in)

Install dependencies:
```bash
pip install -r requirements.txt
