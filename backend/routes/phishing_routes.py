# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — PHISHING & EMAIL SECURITY ROUTES
# ==============================================================================
from flask import Blueprint, request, jsonify
from services.phishing_email_service import PhishingEmailService

phishing_bp = Blueprint("phishing_bp", __name__, url_prefix="/api")
service = PhishingEmailService()

@phishing_bp.route("/email/inbox", methods=["GET"])
def get_emails():
    return jsonify({"emails": service.get_emails()}), 200

@phishing_bp.route("/email/analyze", methods=["POST"])
def analyze_email():
    data = request.get_json() or {}
    return jsonify(service.analyze_raw_header(data.get("header", ""))), 200

@phishing_bp.route("/phishing/campaigns", methods=["GET"])
def get_campaigns():
    return jsonify({"campaigns": service.get_campaigns()}), 200

@phishing_bp.route("/phishing/launch", methods=["POST"])
def launch_campaign():
    data = request.get_json() or {}
    return jsonify(service.launch_campaign(data.get("name"), data.get("department"))), 200
