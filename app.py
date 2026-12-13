#!/usr/bin/env python3
import os
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)   # allow the front‑end (served by Nginx) to call the API

# --------------------------------------------------------------
# Fake data – in a real project you would fetch from a DB
# --------------------------------------------------------------
SERVICES = [
    {
        "title": "Hosting Compartido",
        "description": "Espacio en servidores de alta disponibilidad con panel de control cPanel.",
        "price": "5 €/mes"
    },
    {
        "title": "VPS Cloud",
        "description": "Máquinas virtuales con 2 vCPU, 4 GB RAM y SSD de 80 GB.",
        "price": "20 €/mes"
    },
    {
        "title": "Instalación Home‑Lab",
        "description": "Diseño y montaje de redes domésticas, instalación de Proxmox, Docker y Kubernetes.",
        "price": "A consultar"
    },
    {
        "title": "Actualización de dispositivos",
        "description": "Actualizamos firmware, SO y aplicamos parches de seguridad.",
        "price": "A consultar"
    }
]

# --------------------------------------------------------------
# API routes
# --------------------------------------------------------------
@app.route('/api/services', methods=['GET'])
def get_services():
    return jsonify(SERVICES)

@app.route('/api/contact', methods=['POST'])
def contact():
    payload = request.get_json() or {}
    name = payload.get('name')
    email = payload.get('email')
    message = payload.get('message')
    # Aquí podrías guardar en BD o enviar email. Por ahora, solo devolvemos confirmación.
    print(f"[CONTACT] {name} <{email}>: {message}")   # log en contenedor
    return jsonify({"message": "¡Gracias! Nos pondremos en contacto pronto."})

# --------------------------------------------------------------
# Simple health check
# --------------------------------------------------------------
@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"})

# --------------------------------------------------------------
# Entrypoint
# --------------------------------------------------------------
if __name__ == '__main__':
    # El puerto 5000 será expuesto por Docker y proxy‑reverso por Nginx
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
