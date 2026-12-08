from flask import Flask, jsonify

app = Flask(__name__)

accounts = [
    {
        "account_id": "ACC001",
        "customer_name": "Demo Customer One",
        "balance": 5000.00,
        "status": "ACTIVE"
    },
    {
        "account_id": "ACC002",
        "customer_name": "Demo Customer Two",
        "balance": 8500.00,
        "status": "ACTIVE"
    }
]


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "FinServ Account API"
    }), 200


@app.route("/accounts", methods=["GET"])
def get_accounts():
    return jsonify({
        "total": len(accounts),
        "accounts": accounts
    }), 200


@app.route("/accounts/<account_id>", methods=["GET"])
def get_account(account_id):
    for account in accounts:
        if account["account_id"] == account_id:
            return jsonify(account), 200

    return jsonify({"error": "Account not found"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
