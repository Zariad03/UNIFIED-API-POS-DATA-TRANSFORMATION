from flask import Flask, jsonify

app = Flask(__name__)

# Original source item records.
# SKU IDs remain integers in the source API.

ITEMS = [
    {
        "id": 1,
        "sku_id": 1,
        "sku_name": "Offer Well",
        "quantity": 49,
        "unit_price": 2511398.44,
        "total_price": 2511398.44,
        "currency": "USD",
        "status": "available",
        "created_at": "2026-07-27T17:51:56.101413",
        "transaction_date": "2026-07-12T13:28:20.152189",
    },
    {
        "id": 2,
        "sku_id": 2,
        "sku_name": "Build Better",
        "quantity": 12,
        "unit_price": 149.99,
        "total_price": 1799.88,
        "currency": "USD",
        "status": "available",
        "created_at": "2026-07-27T17:51:56.101413",
        "transaction_date": "2026-07-13T10:15:00.000000",
    },
]

ORDERS = [
    {
        "id": 101,
        "sku_id": 74,
        "sku_name": "Process May",
        "quantity": 3,
        "unit_price": 6455392.0,
        "total_price": 19366176.0,
        "currency": "USD",
        "status": "failed",
        "created_at": "2026-07-27T17:51:56.101413",
        "transaction_date": "2026-07-20T13:44:10.054024",
    },
    {
        "id": 102,
        "sku_id": 75,
        "sku_name": "Move Forward",
        "quantity": 2,
        "unit_price": 89.50,
        "total_price": 179.00,
        "currency": "USD",
        "status": "completed",
        "created_at": "2026-07-27T17:51:56.101413",
        "transaction_date": "2026-07-21T09:30:00.000000",
    },
]


@app.route("/", methods=["GET"])
def home():
    return jsonify(
        {"message": "Fake Trillionaire Source API", "endpoints": ["/items", "/orders"]}
    )


@app.route("/items", methods=["GET"])
def get_items():
    return jsonify(ITEMS)


@app.route("/orders", methods=["GET"])
def get_orders():
    return jsonify(ORDERS)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False)
