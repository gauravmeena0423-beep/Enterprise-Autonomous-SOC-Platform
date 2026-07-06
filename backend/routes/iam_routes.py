# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — IAM & LOGIN AUDIT ROUTES
# ==============================================================================
# Module: backend/routes/iam_routes.py
# Layer Mapping: Section 03 (Identity & Access Management)
# Description: REST API blueprint exposing active Windows user sessions and
#              authentication security audit logs.
# ==============================================================================

from flask import Blueprint, jsonify
from services.iam_service import IAMService

iam_bp = Blueprint("iam_routes", __name__, url_prefix="/api/iam")

@iam_bp.route("/sessions", methods=["GET"])
def get_user_sessions():
    """Returns currently logged in Windows workstation user sessions."""
    data = IAMService.get_user_sessions()
    return jsonify({"count": len(data), "sessions": data}), 200

@iam_bp.route("/audit", methods=["GET"])
def get_security_audit():
    """Returns recent authentication attempts and failed login audit logs."""
    data = IAMService.get_security_audit_logs()
    return jsonify({"count": len(data), "audit_logs": data}), 200
