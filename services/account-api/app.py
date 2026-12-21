from flask import Flask, jsonify, Response, request
import time

from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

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
            service="account-api",
            method=request.method,
            endpoint=endpoint,
            status=str(response.status_code)
        ).inc()

        HTTP_REQUEST_DURATION.labels(
            service="account-api",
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
