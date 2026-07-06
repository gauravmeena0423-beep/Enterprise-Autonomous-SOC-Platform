# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — MASTER FLASK REST API SERVER
# ==============================================================================
# Module: backend/app.py
# Description: Central entry point for the decoupled Flask REST API backend.
#              Serves modular REST blueprints AND hosts the static UI frontend
#              over HTTP to eliminate browser file:// CORS restrictions.
# ==============================================================================

import os
from flask import Flask, jsonify, send_from_directory
from config import SOCConfig

# Import modular route blueprints
from routes.health_routes import health_bp
from routes.siem_routes import siem_bp
from routes.enrichment_routes import enrichment_bp
from routes.soar_routes import soar_bp
from routes.host_routes import host_bp
from routes.iam_routes import iam_bp
from routes.tip_routes import tip_bp
from routes.firewall_routes import firewall_bp
from routes.compliance_routes import compliance_bp
from routes.malware_routes import malware_bp
from routes.phishing_routes import phishing_bp
from routes.ot_physical_routes import ot_bp
from routes.crypto_devsecops_routes import crypto_bp
from routes.ir_reporting_routes import ir_bp

def create_app() -> Flask:
    # Locate absolute path to frontend directory
    frontend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "frontend"))
    
    app = Flask(__name__, static_folder=frontend_dir, static_url_path="")
    app.config.from_object(SOCConfig)

    # Enable manual CORS headers to avoid external dependency bottlenecks
    @app.after_request
    def add_cors_headers(response):
        response.headers["Access-Control-Allow-Origin"] = "*"
        response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
        return response

    # Handle preflight CORS requests globally
    @app.route("/api/<path:path>", methods=["OPTIONS"])
    def handle_options(path):
        return jsonify({"status": "OK"}), 200

    # Register modular blueprints
    app.register_blueprint(health_bp)
    app.register_blueprint(siem_bp)
    app.register_blueprint(enrichment_bp)
    app.register_blueprint(soar_bp)
    app.register_blueprint(host_bp)
    app.register_blueprint(iam_bp)
    app.register_blueprint(tip_bp)
    app.register_blueprint(firewall_bp)
    app.register_blueprint(compliance_bp)
    app.register_blueprint(malware_bp)
    app.register_blueprint(phishing_bp)
    app.register_blueprint(ot_bp)
    app.register_blueprint(crypto_bp)
    app.register_blueprint(ir_bp)

    # Serve Main Frontend Command Center UI over HTTP
    @app.route("/", methods=["GET"])
    @app.route("/index.html", methods=["GET"])
    def serve_index():
        return send_from_directory(app.static_folder, "index.html")

    # API Root Info Endpoint
    @app.route("/api", methods=["GET"])
    @app.route("/api/", methods=["GET"])
    def api_index():
        return jsonify({
            "platform": "Enterprise Autonomous SOC & DFIR Command Center",
            "version": "2.0-PROD",
            "status": "ONLINE",
            "mode": "Decoupled Production Engine",
            "endpoints": [
                "/api/health",
                "/api/stats",
                "/api/enrich",
                "/api/soar/contain",
                "/api/host/stats",
                "/api/host/processes",
                "/api/host/connections",
                "/api/iam/sessions",
                "/api/iam/audit",
                "/api/tip/iocs",
                "/api/firewall/status",
                "/api/firewall/rules",
                "/api/firewall/routing",
                "/api/cloud/status",
                "/api/compliance/status",
                "/api/compliance/benchmarks",
                "/api/dlp/status",
                "/api/dlp/rules",
                "/api/malware/samples",
                "/api/malware/analyze",
                "/api/ueba/users",
                "/api/ueba/anomalies",
                "/api/ueba/trigger",
                "/api/email/inbox",
                "/api/email/analyze",
                "/api/phishing/campaigns",
                "/api/phishing/launch",
                "/api/iot/devices",
                "/api/iot/scan",
                "/api/physical/telemetry",
                "/api/physical/simulate-power",
                "/api/crypto/certificates",
                "/api/crypto/scan",
                "/api/devsecops/pipelines",
                "/api/devsecops/scan",
                "/api/ir/incidents",
                "/api/ir/note",
                "/api/reports/executive"
            ]
        }), 200



    return app



import sys
try:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

if __name__ == "__main__":
    app = create_app()
    port = int(os.environ.get("PORT", 5000))
    print("==============================================================================")
    print(" [+] ENTERPRISE SOC & DFIR PLATFORM - BACKEND ENGINE ONLINE")
    print("==============================================================================")
    print(f" [*] Server listening on : http://localhost:{port}/")
    print(f" [*] Active Environment  : {SOCConfig.ENV}")
    print(" [*] Architecture Layer  : Decoupled Python REST API & Static UI Host")
    print("==============================================================================")
    app.run(host="0.0.0.0", port=port, debug=SOCConfig.DEBUG)

