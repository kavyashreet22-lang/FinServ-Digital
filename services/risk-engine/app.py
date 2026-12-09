from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "FinServ Risk Engine"
    }), 200


@app.route("/risk/check", methods=["POST"])
def check_risk():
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

    if amount > 10000:
        risk_status = "HIGH"
        decision = "REVIEW"
    else:
        risk_status = "LOW"
        decision = "APPROVED"

    return jsonify({
        "account_id": str(account_id),
        "amount": amount,
        "risk_status": risk_status,
        "decision": decision
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
