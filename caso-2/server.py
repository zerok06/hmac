import hmac, hashlib, time, base64
from flask import Flask, request, abort, send_file

app = Flask(__name__)
SECRET_KEY = b"clave_firma_links_456"

def generar_token(file_id):
    ts = str(int(time.time()) + 60)
    msg = f"{file_id}:{ts}".encode()
    sig = hmac.new(SECRET_KEY, msg, hashlib.sha256).hexdigest()
    token = base64.urlsafe_b64encode(f"{ts}:{sig}".encode()).decode()
    return token

def verificar_token(file_id, token):
    try:
        ts, sig = base64.urlsafe_b64decode(token.encode()).decode().split(":")
        if int(ts) < time.time():
            return False
        msg = f"{file_id}:{ts}".encode()
        expected = hmac.new(SECRET_KEY, msg, hashlib.sha256).hexdigest()
        return hmac.compare_digest(expected, sig)
    except Exception:
        return False

@app.route("/link/<file_id>")
def generar_link(file_id):
    token = generar_token(file_id)
    return f"http://127.0.0.1:5000/download/{file_id}?token={token}\n"

@app.route("/download/<file_id>")
def descargar(file_id):
    token = request.args.get("token")
    if not token or not verificar_token(file_id, token):
        abort(403)
    return f"Descargando {file_id} ... (válido y verificado)"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
