import os
from decimal import Decimal
from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

def db_config():
    return {
        "host": os.environ["DB_HOST"],
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.environ["DB_USER"],
        "password": os.environ["DB_PASSWORD"],
        "database": os.getenv("DB_NAME", "ecommerce"),
        "connection_timeout": 10,
    }

def get_connection():
    return mysql.connector.connect(**db_config())

@app.get("/api/health")
def health():
    try:
        conn = get_connection()
        conn.close()
        return jsonify(status="ok", database="connected"), 200
    except (Error, KeyError) as exc:
        app.logger.exception("Health check failed")
        return jsonify(status="error", database="unavailable"), 503

@app.get("/api/products")
def products():
    try:
        conn = get_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT id, name, description, price, stock FROM products ORDER BY id")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        for row in rows:
            row["price"] = float(row["price"])
        return jsonify(rows)
    except Error:
        app.logger.exception("Could not load products")
        return jsonify(error="Could not load products"), 500

@app.post("/api/orders")
def create_order():
    data = request.get_json(silent=True) or {}
    items = data.get("items")
    customer_name = (data.get("customer_name") or "").strip()
    customer_email = (data.get("customer_email") or "").strip()

    if not customer_name or not customer_email or not isinstance(items, list) or not items:
        return jsonify(error="Name, email and at least one item are required"), 400

    normalized = []
    for item in items:
        try:
            product_id = int(item["product_id"])
            quantity = int(item["quantity"])
            if product_id < 1 or quantity < 1 or quantity > 20:
                raise ValueError()
            normalized.append((product_id, quantity))
        except (KeyError, TypeError, ValueError):
            return jsonify(error="Invalid order item"), 400

    conn = None
    try:
        conn = get_connection()
        conn.start_transaction()
        cur = conn.cursor(dictionary=True)
        total = Decimal("0.00")
        order_lines = []
        for product_id, quantity in normalized:
            cur.execute(
                "SELECT id, name, price, stock FROM products WHERE id=%s FOR UPDATE",
                (product_id,)
            )
            product = cur.fetchone()
            if not product or product["stock"] < quantity:
                conn.rollback()
                return jsonify(error="A product is unavailable or has insufficient stock"), 409
            total += product["price"] * quantity
            order_lines.append((product_id, quantity, product["price"]))
        cur.execute(
            "INSERT INTO orders (customer_name, customer_email, total_amount) VALUES (%s,%s,%s)",
            (customer_name, customer_email, total)
        )
        order_id = cur.lastrowid
        for product_id, quantity, unit_price in order_lines:
            cur.execute(
                "INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES (%s,%s,%s,%s)",
                (order_id, product_id, quantity, unit_price)
            )
            cur.execute("UPDATE products SET stock=stock-%s WHERE id=%s", (quantity, product_id))
        conn.commit()
        cur.close()
        return jsonify(message="Order placed", order_id=order_id, total=float(total)), 201
    except Error:
        if conn:
            conn.rollback()
        app.logger.exception("Order creation failed")
        return jsonify(error="Could not place order"), 500
    finally:
        if conn and conn.is_connected():
            conn.close()

@app.get("/")
def index():
    return jsonify(message="Azure Three-Tier E-Commerce API", docs="/api/products")

if __name__ == "__main__":
    # For the learning lab. In production we will run Gunicorn behind a service manager.
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
