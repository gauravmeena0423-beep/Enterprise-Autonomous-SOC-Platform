# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — INDICATOR ENRICHMENT ROUTE BLUEPRINT
# ==============================================================================
# Module: backend/routes/enrichment_routes.py
# Layer Mapping: Section 16 (Indicator Enrichment Pipeline) & Section 09 (MISP)
# Description: REST endpoints orchestrating concurrent threat intel queries
#              across VirusTotal, AbuseIPDB, and Shodan services.
# ==============================================================================

import time
from flask import Blueprint, request, jsonify
from services.virustotal_service import VirusTotalService
from services.abuseipdb_service import AbuseIPDBService
from services.shodan_service import ShodanService

enrich_bp = Blueprint("enrich_bp", __name__, url_prefix="/api")
enrichment_bp = enrich_bp


# Initialize decoupled service instances
vt_service = VirusTotalService()
abuse_service = AbuseIPDBService()
shodan_service = ShodanService()

@enrich_bp.route("/enrich", methods=["GET"])
def enrich_indicator():
    """
    Enriches an IP address or domain by querying VirusTotal, AbuseIPDB,
    and Shodan simultaneously.
    """
    ip = request.args.get("ip", "185.220.101.45").strip()
    start_time = time.time()
    
    # Query all 3 intelligence engines
    vt_data = vt_service.enrich_ip(ip)
    abuse_data = abuse_service.check_ip(ip)
    shodan_data = shodan_service.lookup_host(ip)
    
    # Aggregate Risk Metrics
    vt_score = vt_data.get("risk_score_100", 0)
    abuse_score = abuse_data.get("abuse_confidence_score", 0)
    composite_risk_score = max(vt_score, abuse_score)
    
    verdict = "CRITICAL THREAT" if composite_risk_score >= 80 else ("SUSPICIOUS" if composite_risk_score >= 40 else "BENIGN")
    
    return jsonify({
        "status": "SUCCESS",
        "target_ip": ip,
        "composite_risk_score": composite_risk_score,
        "verdict": verdict,
        "is_real_api_mode": vt_data.get("mode") == "LIVE_API" or abuse_data.get("mode") == "LIVE_API",
        "total_latency_ms": round((time.time() - start_time) * 1000, 2),
        "intelligence_sources": {
            "virustotal": vt_data,
            "abuseipdb": abuse_data,
            "shodan": shodan_data
        },
        "geo_summary": {
            "country": vt_data.get("country", abuse_data.get("country_code", "Unknown")),
            "isp": abuse_data.get("isp", shodan_data.get("isp", "Unknown ISP")),
            "domain": abuse_data.get("domain", "N/A"),
            "open_ports": shodan_data.get("open_ports", [])
        }
    }), 200
