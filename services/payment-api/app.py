from flask import Flask, request, jsonify
from datetime import datetime, timezone
import uuid
import os
import requests

app = Flask(__name__)

payments = []

RISK_ENGINE_URL = os.getenv(
    "RISK_ENGINE_URL",
    "http://risk-engine.risk.svc.cluster.local"
)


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

    if amount is None or not account_id:
        return jsonify({
            "error": "amount and account_id are required"
        }), 400

    try:
        amount = float(amount)
    except (TypeError, ValueError):
        return jsonify({"error": "amount must be a number"}), 400

    if amount <= 0:
        return jsonify({
            "error": "amount must be greater than zero"
        }), 400

    try:
        risk_response = requests.post(
            f"{RISK_ENGINE_URL}/risk/check",
            json={
                "account_id": str(account_id),
                "amount": amount
            },
            timeout=5
        )
        risk_response.raise_for_status()
        risk_result = risk_response.json()

    except requests.RequestException:
        return jsonify({
            "error": "Risk Engine is unavailable. Payment was not processed."
        }), 503

    payment = {
        "payment_id": str(uuid.uuid4()),
        "account_id": str(account_id),
        "amount": amount,
        "risk_status": risk_result["risk_status"],
        "decision": risk_result["decision"],
        "status": risk_result["decision"],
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
    app.run(host="0.0.0.0", port=8080)
