# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — OT / IOT & PHYSICAL SECURITY ROUTES
# ==============================================================================
from flask import Blueprint, request, jsonify
from services.ot_physical_service import OtPhysicalService

ot_bp = Blueprint("ot_bp", __name__, url_prefix="/api")
service = OtPhysicalService()

@ot_bp.route("/iot/devices", methods=["GET"])
def get_devices():
    return jsonify({"devices": service.get_iot_devices()}), 200

@ot_bp.route("/iot/scan", methods=["POST"])
def scan_device():
    data = request.get_json() or {}
    return jsonify(service.scan_device(data.get("device_id"))), 200

@ot_bp.route("/physical/telemetry", methods=["GET"])
def get_telemetry():
    return jsonify(service.get_physical_telemetry()), 200

@ot_bp.route("/physical/simulate-power", methods=["POST"])
def simulate_power():
    return jsonify(service.trigger_power_simulation()), 200
