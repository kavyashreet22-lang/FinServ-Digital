from flask import Flask, request, jsonify, Response
from datetime import datetime, timezone
import uuid
import os
import requests
import time

from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

payments = []

RISK_ENGINE_URL = os.getenv(
    "RISK_ENGINE_URL",
    "http://risk-engine.risk.svc.cluster.local"
)

HTTP_REQUESTS = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["service", "method", "endpoint", "status"]
)

HTTP_REQUEST_DURATION = Histogram(
    "http_request_duration_seconds",
    "HTTP request duration in seconds",
    ["service", "method", "endpoint"]
)


@app.before_request
def start_request_timer():
    request.start_time = time.perf_counter()


@app.after_request
def record_request_metrics(response):
    if request.path != "/metrics":
        elapsed = time.perf_counter() - getattr(
            request, "start_time", time.perf_counter()
        )

        endpoint = request.url_rule.rule if request.url_rule else "unmatched"

        HTTP_REQUESTS.labels(
            service="payment-api",
            method=request.method,
            endpoint=endpoint,
            status=str(response.status_code)
        ).inc()

        HTTP_REQUEST_DURATION.labels(
            service="payment-api",
            method=request.method,
            endpoint=endpoint
        ).observe(elapsed)

    return response


@app.route("/metrics", methods=["GET"])
def metrics():
    return Response(
        generate_latest(),
        mimetype=CONTENT_TYPE_LATEST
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
