import sqlite3
import string
import random
from flask import Flask, request, redirect, jsonify, render_template

app = Flask(__name__)
DB_NAME = "urls.db"

# 1. Initialize the SQLite database
def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS urls (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                short_code TEXT UNIQUE NOT NULL,
                long_url TEXT NOT NULL,
                clicks INTEGER DEFAULT 0
            )
        """)

# 2. Generate a random 6-character Base62 code (a-z, A-Z, 0-9)
def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars, k=length))

# 3. Frontend page
@app.route("/")
def index():
    return render_template("index.html")

# 4. Endpoint to list all shortened URLs and click counts
@app.route("/api/urls", methods=["GET"])
def list_urls():
    with sqlite3.connect(DB_NAME) as conn:
        rows = conn.execute(
            "SELECT short_code, long_url, clicks FROM urls ORDER BY id DESC"
        ).fetchall()

    urls = [
        {
            "short_code": row[0],
            "short_url": f"{request.host_url}{row[0]}",
            "long_url": row[1],
            "clicks": row[2],
        }
        for row in rows
    ]
    return jsonify({"urls": urls}), 200

# 5. Endpoint to shorten a URL (Write)
@app.route("/shorten", methods=["POST"])
def shorten_url():
    data = request.get_json(silent=True) or {}
    long_url = (data.get("url") or "").strip()

    if not long_url:
        return jsonify({"error": "Missing 'url' in request body"}), 400

    with sqlite3.connect(DB_NAME) as conn:
        # Keep generating until we find an unused code (avoids collisions)
        while True:
            short_code = generate_short_code()
            try:
                conn.execute(
                    "INSERT INTO urls (short_code, long_url) VALUES (?, ?)",
                    (short_code, long_url)
                )
                break
            except sqlite3.IntegrityError:
                continue  # Code already exists, try another

    short_url = f"{request.host_url}{short_code}"
    return jsonify({"short_url": short_url, "short_code": short_code}), 201

# 6. Endpoint to redirect to the original URL (Read)
@app.route("/<short_code>")
def redirect_to_url(short_code):
    with sqlite3.connect(DB_NAME) as conn:
        row = conn.execute(
            "SELECT long_url FROM urls WHERE short_code = ?",
            (short_code,)
        ).fetchone()

        if row is None:
            return jsonify({"error": "Short URL not found"}), 404

        # Track click analytics
        conn.execute(
            "UPDATE urls SET clicks = clicks + 1 WHERE short_code = ?",
            (short_code,)
        )

    # HTTP 302 Found (Temporary Redirect)
    return redirect(row[0], code=302)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)