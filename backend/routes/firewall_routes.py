# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — PERIMETER FIREWALL & CLOUD ROUTES
# ==============================================================================
# Module: backend/routes/firewall_routes.py
# Layer Mapping: Section 02 (Perimeter Defense) & Section 05 (Cloud Security)
# Description: REST API endpoints for firewall ACL inspection, rule creation,
#              packet filtering toggles, and zero-trust cloud gateways.
# ==============================================================================

from flask import Blueprint, request, jsonify
from services.firewall_service import FirewallService

firewall_bp = Blueprint("firewall_bp", __name__, url_prefix="/api")
firewall_service = FirewallService()

@firewall_bp.route("/firewall/status", methods=["GET"])
def get_firewall_status():
    """Returns overall firewall engine health and packet inspection stats."""
    return jsonify(firewall_service.get_status()), 200

@firewall_bp.route("/firewall/rules", methods=["GET"])
def get_acl_rules():
    """Returns active ACL rules sorted by priority."""
    return jsonify({"rules": firewall_service.get_rules()}), 200

@firewall_bp.route("/firewall/rules", methods=["POST"])
def add_acl_rule():
    """Adds a new custom ACL rule to the perimeter engine."""
    data = request.get_json() or {}
    action = data.get("action", "DENY")
    protocol = data.get("protocol", "TCP")
    source = data.get("source", "Any")
    dest_port = data.get("dest_port", "Any")
    description = data.get("description", "User Defined Firewall Rule")
    
    result = firewall_service.add_rule(action, protocol, source, dest_port, description)
    return jsonify(result), 201

@firewall_bp.route("/firewall/toggle/<rule_id>", methods=["POST"])
def toggle_acl_rule(rule_id):
    """Toggles an ACL rule enabled or disabled state."""
    result = firewall_service.toggle_rule(rule_id)
    if result["status"] == "ERROR":
        return jsonify(result), 404
    return jsonify(result), 200

@firewall_bp.route("/firewall/routing", methods=["GET"])
def get_routing_table():
    """Returns perimeter routing policies and gateway interfaces."""
    return jsonify({"routes": firewall_service.get_routing_table()}), 200

@firewall_bp.route("/cloud/status", methods=["GET"])
def get_cloud_status():
    """Returns Section 05 Cloud Zero-Trust Gateway status and telemetry."""
    return jsonify({
        "status": "ONLINE",
        "zero_trust_mesh": "ACTIVE (Mutual TLS 1.3 Encryption)",
        "cloud_provider_count": 3,
        "total_active_tunnels": 6,
        "gateways": firewall_service.get_cloud_gateways()
    }), 200
