from flask import Flask, request, jsonify
from datetime import datetime, timezone
import uuid

app = Flask(__name__)

payments = []

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "FinServ Payment API"
    }), 200


@app.route("/payments", methods=["POST"])
def create_payment():
    data = request.get_json(silent=True) or {}

    amount = data.get("amount")
    account_id = data.get("account_id")

    if amount is None or account_id is None:
        return jsonify({
            "error": "amount and account_id are required"
        }), 400

    try:
        amount = float(amount)
    except (TypeError, ValueError):
        return jsonify({"error": "amount must be a number"}), 400

    if amount <= 0:
        return jsonify({"error": "amount must be greater than zero"}), 400

    payment = {
        "payment_id": str(uuid.uuid4()),
        "account_id": str(account_id),
        "amount": amount,
        "status": "APPROVED",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    payments.append(payment)

    return jsonify(payment), 201


@app.route("/payments", methods=["GET"])
def get_payments():
    return jsonify({
        "total": len(payments),
        "payments": payments
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8443)