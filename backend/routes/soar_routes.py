# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — SOAR CONTAINMENT ROUTE BLUEPRINT
# ==============================================================================
# Module: backend/routes/soar_routes.py
# Layer Mapping: Section 12 (SOAR), Section 15 (Automation) & Section 01 (pfSense)
# Description: REST endpoints exposing automated firewall blocking and EDR
#              isolation playbooks to analysts and webhook triggers.
# ==============================================================================

from flask import Blueprint, request, jsonify
from services.soar_engine_service import SOAREngineService

soar_bp = Blueprint("soar_bp", __name__, url_prefix="/api/soar")
soar_engine = SOAREngineService()

@soar_bp.route("/contain", methods=["POST"])
def execute_soar_containment():
    """
    Executes automated containment SLA against an attacker IP.
    Expects JSON payload: {"ip": "185.220.101.45", "case_id": "CASE-2026-0042"}
    """
    data = request.get_json(silent=True) or {}
    ip = data.get("ip", request.args.get("ip", "185.220.101.45")).strip()
    case_id = data.get("case_id", request.args.get("case_id", "CASE-2026-0042")).strip()
    reason = data.get("reason", "Automated SIEM High-Risk Detection")
    
    result = soar_engine.execute_containment(target_ip=ip, incident_case_id=case_id, reason=reason)
    return jsonify(result), 200

@soar_bp.route("/playbooks", methods=["GET"])
def list_playbooks():
    """Returns all available automated response playbooks in the platform."""
    return jsonify({
        "total_playbooks": 3,
        "playbooks": [
            {"id": "PB-01", "name": "pfSense & Wazuh Automated Containment", "trigger": "Wazuh P1 Alert / Manual Button", "target_sla": "< 15 seconds", "status": "ACTIVE"},
            {"id": "PB-02", "name": "Bulk Threat Intel IOC Enrichment", "trigger": "New Indicator in MISP", "target_sla": "< 5 seconds", "status": "ACTIVE"},
            {"id": "PB-03", "name": "TheHive Case Ticket Escalation", "trigger": "AbuseIPDB Score > 80", "target_sla": "< 2 seconds", "status": "ACTIVE"}
        ]
    }), 200
