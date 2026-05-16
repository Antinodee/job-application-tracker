from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

DB_PATH = "jobtracker.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Applied',
            date_applied TEXT NOT NULL,
            location TEXT,
            url TEXT,
            notes TEXT,
            created_at TEXT DEFAULT (datetime('now'))
        )
    """)
    conn.commit()
    conn.close()

# ── Routes ──────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/applications", methods=["GET"])
def get_applications():
    status_filter = request.args.get("status")
    conn = get_db()
    if status_filter and status_filter != "All":
        rows = conn.execute(
            "SELECT * FROM applications WHERE status = ? ORDER BY date_applied DESC",
            (status_filter,)
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT * FROM applications ORDER BY date_applied DESC"
        ).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route("/api/applications", methods=["POST"])
def add_application():
    data = request.get_json()
    required = ["company", "role", "date_applied"]
    for field in required:
        if not data.get(field):
            return jsonify({"error": f"{field} is required"}), 400

    conn = get_db()
    cursor = conn.execute("""
        INSERT INTO applications (company, role, status, date_applied, location, url, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        data["company"],
        data["role"],
        data.get("status", "Applied"),
        data["date_applied"],
        data.get("location", ""),
        data.get("url", ""),
        data.get("notes", "")
    ))
    conn.commit()
    new_id = cursor.lastrowid
    row = conn.execute("SELECT * FROM applications WHERE id = ?", (new_id,)).fetchone()
    conn.close()
    return jsonify(dict(row)), 201

@app.route("/api/applications/<int:app_id>", methods=["PUT"])
def update_application(app_id):
    data = request.get_json()
    conn = get_db()
    existing = conn.execute("SELECT * FROM applications WHERE id = ?", (app_id,)).fetchone()
    if not existing:
        conn.close()
        return jsonify({"error": "Not found"}), 404

    conn.execute("""
        UPDATE applications
        SET company=?, role=?, status=?, date_applied=?, location=?, url=?, notes=?
        WHERE id=?
    """, (
        data.get("company", existing["company"]),
        data.get("role", existing["role"]),
        data.get("status", existing["status"]),
        data.get("date_applied", existing["date_applied"]),
        data.get("location", existing["location"]),
        data.get("url", existing["url"]),
        data.get("notes", existing["notes"]),
        app_id
    ))
    conn.commit()
    row = conn.execute("SELECT * FROM applications WHERE id = ?", (app_id,)).fetchone()
    conn.close()
    return jsonify(dict(row))

@app.route("/api/applications/<int:app_id>", methods=["DELETE"])
def delete_application(app_id):
    conn = get_db()
    existing = conn.execute("SELECT * FROM applications WHERE id = ?", (app_id,)).fetchone()
    if not existing:
        conn.close()
        return jsonify({"error": "Not found"}), 404
    conn.execute("DELETE FROM applications WHERE id = ?", (app_id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Deleted successfully"})

@app.route("/api/stats", methods=["GET"])
def get_stats():
    conn = get_db()
    total = conn.execute("SELECT COUNT(*) as c FROM applications").fetchone()["c"]
    statuses = conn.execute(
        "SELECT status, COUNT(*) as count FROM applications GROUP BY status"
    ).fetchall()
    conn.close()
    stats = {"total": total, "by_status": {row["status"]: row["count"] for row in statuses}}
    return jsonify(stats)

if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)
