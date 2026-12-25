# Python URL Shortener

A lightweight backend URL shortener built with **Python**, **Flask**, and **SQLite**. It converts long URLs into unique 6-character short links, handles HTTP 302 redirects, and tracks click counts for each link.

## Features

* **URL Shortening:** Generates collision-free 6-character Base62 (`a-z`, `A-Z`, `0-9`) short codes.
* **Fast Redirection:** Uses an indexed `UNIQUE` column in SQLite for fast lookups and returns an `HTTP 302` redirect.
* **Click Analytics:** Automatically increments a click counter in the database on every visit.
* **Zero External Database Setup:** Uses Python's built-in `sqlite3` module to store links locally.

## Tech Stack

* **Backend:** Python 3, Flask
* **Database:** SQLite

## Project Structure

```text
.
├── app.py              # Main Flask application and database logic
├── requirements.txt    # Python dependencies
├── .gitignore          # Ignored files (local DB, cache, venv)
└── README.md           # Project documentation
