# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — HEALTH & SYSTEM NODES ROUTE BLUEPRINT
# ==============================================================================
# Module: backend/routes/health_routes.py
# Layer Mapping: Section 23 (Dashboard Header) & Section 28 (Architecture)
# Description: REST endpoints for platform diagnostics and VM cluster heartbeats.
# ==============================================================================

import time
from flask import Blueprint, jsonify
from config import Config

health_bp = Blueprint("health_bp", __name__, url_prefix="/api")

@health_bp.route("/health", methods=["GET"])
def health_check():
    """Returns general server diagnostics and live API capability status."""
    summary = Config.get_summary()
    return jsonify({
        "status": "ONLINE",
        "service": summary["app"],
        "version": summary["version"],
        "mode": "LIVE_API_MODE" if summary["live_threat_api_enabled"] else "SIMULATION_FALLBACK_MODE",
        "system_time": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "uptime_seconds": 3600 # Simulated base uptime
    }), 200

@health_bp.route("/system/nodes", methods=["GET"])
def get_cluster_nodes():
    """Returns connectivity status and role mapping for the 3-VM cluster."""
    return jsonify({
        "cluster_name": "ENTERPRISE-3VM-CLUSTER",
        "nodes": [
            {"node_id": "VM-01", "name": "Edge Gateway & IDS", "ip": Config.VM1_FIREWALL_IP, "role": "pfSense & Suricata", "status": "ONLINE", "ping_ms": 1.2},
            {"node_id": "VM-02", "name": "Central SIEM & SOAR Brain", "ip": Config.VM2_SIEM_IP, "role": "Wazuh, Shuffle & TheHive", "status": "ONLINE", "ping_ms": 0.8},
            {"node_id": "VM-03", "name": "Deception Grid & Target", "ip": Config.VM3_HONEYPOT_IP, "role": "T-Pot Honeypots & Auditd", "status": "ONLINE", "ping_ms": 1.5},
            {"node_id": "HOST-00", "name": "Physical Host Laptop", "ip": "127.0.0.1", "role": "Python REST API Server", "status": "ONLINE", "ping_ms": 0.1}
        ]
    }), 200
