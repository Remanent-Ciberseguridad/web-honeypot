from flask import Flask, request, send_file
from datetime import datetime
import json, os

app = Flask(__name__)

LOG_FILE = os.path.expanduser("~/proyectos/honeypot/logs/intentos.json")

def guardar_intento(datos):
    logs = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            try:
                logs = json.load(f)
            except:
                logs = []
    logs.append(datos)
    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=2, ensure_ascii=False)

@app.route("/wp-login.html", methods=["GET"])
def login_page():
    return send_file("/var/www/html/wp-login.html")

@app.route("/wp-login.html", methods=["POST"])
def capturar():
    intento = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "ip":        request.remote_addr,
        "usuario":   request.form.get("log", ""),
        "password":  request.form.get("pwd", ""),
        "user_agent": request.headers.get("User-Agent", "")
    }
    guardar_intento(intento)
    print(f"\n[!] INTENTO CAPTURADO → {intento['ip']} | {intento['usuario']} / {intento['password']}")
    return """
    <html><body style='background:#0d1117;color:#e6edf3;font-family:sans-serif;
    display:flex;align-items:center;justify-content:center;height:100vh;margin:0'>
    <div style='text-align:center'>
      <h2 style='color:#f85149'>Access Denied</h2>
      <p style='color:#8b949e'>Too many failed attempts. Please contact your administrator.</p>
    </div></body></html>
    """, 403

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
