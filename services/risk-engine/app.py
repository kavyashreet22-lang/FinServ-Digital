from flask import Flask, request, jsonify, Response
import time

from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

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
            service="risk-engine",
            method=request.method,
            endpoint=endpoint,
            status=str(response.status_code)
        ).inc()

        HTTP_REQUEST_DURATION.labels(
            service="risk-engine",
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
