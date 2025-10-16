import hmac, hashlib, requests, json

SECRET_KEY = b"clave_api_segura_123"
data = {"order_id": 1001, "amount": 500, "user": "alice"}

body = json.dumps(data).encode()
signature = hmac.new(SECRET_KEY, body, hashlib.sha256).hexdigest()

headers = {
    "X-API-KEY": "cliente001",
    "X-SIGNATURE": signature,
    "Content-Type": "application/json"
}

r = requests.post("http://127.0.0.1:5000/api/order", data=body, headers=headers)
print("Respuesta del servidor:", r.status_code, r.json())
