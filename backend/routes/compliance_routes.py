# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — COMPLIANCE & DLP ROUTES
# ==============================================================================
# Module: backend/routes/compliance_routes.py
# Layer Mapping: Section 24 (Compliance & Governance) & Section 19 (DLP & Privacy)
# Description: REST API endpoints for CIS OS hardening benchmark audits,
#              compliance scanning, and real-time DLP secret/PII leak inspection.
# ==============================================================================

from flask import Blueprint, request, jsonify
from services.compliance_dlp_service import ComplianceDlpService

compliance_bp = Blueprint("compliance_bp", __name__, url_prefix="/api")
service = ComplianceDlpService()

@compliance_bp.route("/compliance/status", methods=["GET"])
def get_compliance_status():
    """Returns overall CIS benchmark audit score and summary."""
    return jsonify(service.get_cis_status()), 200

@compliance_bp.route("/compliance/benchmarks", methods=["GET"])
def get_benchmarks():
    """Returns detailed list of CIS checks and remediation steps."""
    return jsonify({"benchmarks": service.get_cis_benchmarks()}), 200

@compliance_bp.route("/compliance/scan", methods=["POST"])
def run_compliance_scan():
    """Re-runs live Windows host compliance audit."""
    return jsonify(service.run_compliance_scan()), 200

@compliance_bp.route("/dlp/status", methods=["GET"])
def get_dlp_status():
    """Returns DLP engine status and leak statistics."""
    return jsonify(service.get_dlp_status()), 200

@compliance_bp.route("/dlp/rules", methods=["GET"])
def get_dlp_rules():
    """Returns active DLP regex rules and pattern matchers."""
    return jsonify({"rules": service.get_dlp_rules()}), 200

@compliance_bp.route("/dlp/scan", methods=["POST"])
def scan_for_secrets():
    """Scans submitted text payload or code snippet for exposed secrets/PII."""
    data = request.get_json() or {}
    payload = data.get("payload", "")
    result = service.scan_payload_for_secrets(payload)
    return jsonify(result), 200
