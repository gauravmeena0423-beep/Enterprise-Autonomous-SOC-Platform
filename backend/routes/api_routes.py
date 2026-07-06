from flask import Blueprint, jsonify, request
from services.enrichment_service import EnrichmentService
from services.soar_engine import SOAREngine
from services.siem_service import SIEMService

api_bp = Blueprint('api', __name__)

@api_bp.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        "status": "ONLINE",
        "service": "Enterprise SOC & DFIR Backend Engine",
        "version": "2.0-PROD",
        "api_keys_loaded": True
    })

@api_bp.route('/stats', methods=['GET'])
def get_stats():
    stats = SIEMService.get_live_stats()
    return jsonify(stats)

@api_bp.route('/enrich', methods=['GET'])
def enrich_ip():
    ip = request.args.get('ip', '185.220.101.45')
    data = EnrichmentService.enrich_ip(ip)
    return jsonify(data)

@api_bp.route('/soar/contain', methods=['POST'])
def trigger_containment():
    payload = request.get_json() or {}
    ip = payload.get('ip', '185.220.101.45')
    case_id = payload.get('case_id', 'CASE-2026-0042')
    result = SOAREngine.execute_containment(ip, case_id)
    return jsonify(result)

@api_bp.route('/soar/logs', methods=['GET'])
def get_soar_logs():
    logs = SOAREngine.get_audit_logs()
    return jsonify({"total_records": len(logs), "logs": logs})
