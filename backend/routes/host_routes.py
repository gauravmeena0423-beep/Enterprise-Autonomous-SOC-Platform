# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — WINDOWS HOST MONITORING ROUTES
# ==============================================================================
# Module: backend/routes/host_routes.py
# Layer Mapping: Section 04 (Endpoint Windows) & Section 07 (NSM)
# Description: Decoupled REST API blueprint exposing real-time telemetry,
#              active processes, and network socket connections of the host PC.
# ==============================================================================

from flask import Blueprint, jsonify, request
from services.host_monitor_service import HostMonitorService

host_bp = Blueprint("host_routes", __name__, url_prefix="/api/host")

@host_bp.route("/stats", methods=["GET"])
def get_host_stats():
    """Returns real-time Windows laptop CPU, RAM, Disk, and OS metrics."""
    data = HostMonitorService.get_system_metrics()
    return jsonify(data), 200

@host_bp.route("/processes", methods=["GET"])
def get_host_processes():
    """Returns top active running processes by memory usage."""
    limit = int(request.args.get("limit", 15))
    data = HostMonitorService.get_active_processes(limit=limit)
    return jsonify({"count": len(data), "processes": data}), 200

@host_bp.route("/connections", methods=["GET"])
def get_host_connections():
    """Returns live TCP/UDP listening sockets and outbound connections."""
    limit = int(request.args.get("limit", 20))
    data = HostMonitorService.get_network_connections(limit=limit)
    return jsonify({"count": len(data), "connections": data}), 200

@host_bp.route("/kill", methods=["POST"])
def kill_process():
    """Terminates a running process by PID."""
    payload = request.get_json() or {}
    pid = int(payload.get("pid", 0))
    if not pid:
        return jsonify({"status": "ERROR", "message": "Missing required parameter 'pid'"}), 400
    res = HostMonitorService.terminate_process(pid)
    status_code = 200 if res["status"] == "SUCCESS" else 500
    return jsonify(res), status_code
