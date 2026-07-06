# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — CRYPTOGRAPHY & DEVSECOPS ROUTES
# ==============================================================================
from flask import Blueprint, request, jsonify
from services.crypto_devsecops_service import CryptoDevsecopsService

crypto_bp = Blueprint("crypto_bp", __name__, url_prefix="/api")
service = CryptoDevsecopsService()

@crypto_bp.route("/crypto/certificates", methods=["GET"])
def get_certs():
    return jsonify({"certificates": service.get_certificates()}), 200

@crypto_bp.route("/crypto/scan", methods=["POST"])
def scan_domain():
    data = request.get_json() or {}
    return jsonify(service.scan_custom_domain(data.get("domain"))), 200

@crypto_bp.route("/devsecops/pipelines", methods=["GET"])
def get_pipelines():
    return jsonify({"pipelines": service.get_pipelines()}), 200

@crypto_bp.route("/devsecops/scan", methods=["POST"])
def scan_pipeline():
    data = request.get_json() or {}
    return jsonify(service.run_pipeline_scan(data.get("repository"))), 200
