import os
from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

# ── Health check — utilisé par K8s readinessProbe ─────────
@app.route('/health')
def health():
    return jsonify({
        'status': 'ok',
        'service': os.environ.get('SERVICE_NAME', 'test-microservice'),
        'timestamp': datetime.utcnow().isoformat()
    }), 200

# ── Affiche les variables d'environnement injectées ────────
@app.route('/env')
def show_env():
    # Variables injectées par DevBoard via ConfigMap + Secret K8s
    devboard_vars = {
        key: value
        for key, value in os.environ.items()
        # On exclut les variables système K8s pour la lisibilité
        if not key.startswith(('KUBERNETES_', 'HOME', 'PATH', 'HOSTNAME'))
    }
    return jsonify({
        'message': 'Variables injectées par DevBoard',
        'count': len(devboard_vars),
        'variables': devboard_vars
    }), 200

# ── Route principale ───────────────────────────────────────
@app.route('/')
def index():
    return jsonify({
        'service': 'DevBoard Test Microservice',
        'status': 'running',
        'routes': {
            '/health': 'Health check K8s',
            '/env':    'Variables injectées par DevBoard',
        }
    }), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f"[TEST-MS] Démarrage sur port {port}")
    app.run(host='0.0.0.0', port=port)
