import hmac, hashlib
from flask import Flask, request, jsonify

app = Flask(__name__)

SECRET_KEY = b"admin123"

@app.route("/api/order", methods=["POST"])
def order():
    api_key = request.headers.get("X-API-KEY")
    signature = request.headers.get("X-SIGNATURE")
    body = request.get_data()

    # El servidor calcula su propia firma del body
    expected_sig = hmac.new(SECRET_KEY, body, hashlib.sha256).hexdigest()

    if not hmac.compare_digest(expected_sig, signature):
        return jsonify({"status": "error", "msg": "Firma inválida"}), 401

    return jsonify({"status": "ok", "msg": "Orden aceptada", "api_key": api_key})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
