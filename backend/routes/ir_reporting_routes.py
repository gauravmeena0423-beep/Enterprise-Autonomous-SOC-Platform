# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — IR WAR ROOM & EXECUTIVE REPORTING ROUTES
# ==============================================================================
from flask import Blueprint, request, jsonify
from services.ir_reporting_service import IrReportingService

ir_bp = Blueprint("ir_bp", __name__, url_prefix="/api")
service = IrReportingService()

@ir_bp.route("/ir/incidents", methods=["GET"])
def get_incidents():
    return jsonify({"incidents": service.get_incidents()}), 200

@ir_bp.route("/ir/note", methods=["POST"])
def add_note():
    data = request.get_json() or {}
    return jsonify(service.add_timeline_note(data.get("incident_id"), data.get("author"), data.get("note"))), 200

@ir_bp.route("/reports/executive", methods=["GET"])
def get_exec_report():
    return jsonify(service.generate_exec_report()), 200
