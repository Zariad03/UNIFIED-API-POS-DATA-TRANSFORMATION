import sqlite3
from pathlib import Path
from flask import Flask, jsonify

app = Flask(__name__)

# Create the database in the same folder as this file.
DB_PATH = Path(__file__).with_name("unified_pos.db")


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        # Unified ITEMS model
        connection.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY,
                sku_id TEXT NOT NULL,
                sku_name TEXT NOT NULL,
                quantity INTEGER,
                unit_price REAL,
                total_price REAL,
                currency TEXT,
                status TEXT,
                created_at TEXT,
                transaction_date TEXT,
                source_type TEXT DEFAULT 'items'
            )
        """)

        # Unified ORDERS model
        connection.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY,
                sku_id TEXT NOT NULL,
                sku_name TEXT NOT NULL,
                quantity INTEGER,
                unit_price REAL,
                total_price REAL,
                currency TEXT,
                status TEXT,
                created_at TEXT,
                transaction_date TEXT,
                source_type TEXT DEFAULT 'orders'
            )
        """)


def fetch_records(table_name):
    if table_name not in ["items", "orders"]:
        raise ValueError("Invalid table name")

    with get_connection() as connection:
        rows = connection.execute(f"SELECT * FROM {table_name} ORDER BY id").fetchall()

        return [dict(row) for row in rows]


@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Unified POS API", "endpoints": ["/items", "/orders"]})


@app.route("/items", methods=["GET"])
def get_items():
    return jsonify(fetch_records("items"))


@app.route("/orders", methods=["GET"])
def get_orders():
    return jsonify(fetch_records("orders"))


# Create the database tables.
initialize_database()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002, debug=False)
