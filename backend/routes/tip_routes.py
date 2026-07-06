# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — THREAT INTELLIGENCE PLATFORM (TIP) ROUTES
# ==============================================================================
# Module: backend/routes/tip_routes.py
# Layer Mapping: Section 09 (Threat Intelligence Platform)
# Description: REST API blueprint exposing personal custom IP blocklists,
#              file hash IOCs, and domain blacklists.
# ==============================================================================

from flask import Blueprint, jsonify, request
from services.tip_service import TIPService

tip_bp = Blueprint("tip_routes", __name__, url_prefix="/api/tip")

@tip_bp.route("/iocs", methods=["GET"])
def get_iocs():
    """Returns all registered personal threat indicators."""
    data = TIPService.get_all_iocs()
    return jsonify({"count": len(data), "iocs": data}), 200

@tip_bp.route("/add", methods=["POST"])
def add_ioc():
    """Adds a new custom threat indicator to the personal blocklist."""
    payload = request.get_json() or {}
    ioc_type = payload.get("type", "IP_ADDRESS")
    value = payload.get("value", "")
    actor = payload.get("actor", "Personal Blacklist")
    severity = payload.get("severity", "HIGH")
    
    if not value:
        return jsonify({"status": "ERROR", "message": "Missing indicator value"}), 400
        
    res = TIPService.add_ioc(ioc_type, value, actor, severity)
    return jsonify(res), 200

@tip_bp.route("/delete/<ioc_id>", methods=["DELETE"])
def delete_ioc(ioc_id):
    """Removes a threat indicator from the personal blocklist."""
    res = TIPService.delete_ioc(ioc_id)
    status_code = 200 if res["status"] == "SUCCESS" else 404
    return jsonify(res), status_code
