# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — VIRUSTOTAL v3 API SERVICE
# ==============================================================================
# Module: backend/services/virustotal_service.py
# Layer Mapping: Section 16 (Indicator Enrichment Pipeline)
# Description: Advanced REST client for querying VirusTotal v3 IP/Hash reports
#              with automatic rate-limiting, error recovery, and demo fallback.
# ==============================================================================

import os
import time
import logging
import requests
from typing import Dict, Any, Optional

logger = logging.getLogger("EnterpriseSOC-VirusTotal")

class VirusTotalService:
    """
    Production-grade client for VirusTotal API v3.
    Decoupled from Flask routing to allow standalone CLI or background task usage.
    """
    BASE_URL = "https://www.virustotal.com/api/v3"

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("VIRUSTOTAL_API_KEY", "")
        self.headers = {
            "x-apikey": self.api_key,
            "Accept": "application/json",
            "User-Agent": "Enterprise-SOC-DFIR-Platform/2.0-PROD"
        }
        self.is_real_mode = bool(self.api_key and "your_" not in self.api_key.lower() and len(self.api_key) > 20)

    def enrich_ip(self, ip_address: str) -> Dict[str, Any]:
        """
        Queries VirusTotal v3 for an IP address reputation report.
        Falls back to realistic deterministic enterprise simulation if API key is unconfigured.
        """
        start_time = time.time()
        
        if not self.is_real_mode:
            logger.info(f"[SIMULATION] Executing VirusTotal fallback model for IP: {ip_address}")
            return self._generate_fallback_report(ip_address, start_time)

        endpoint = f"{self.BASE_URL}/ip_addresses/{ip_address}"
        try:
            logger.info(f"[LIVE-API] Querying VirusTotal v3 for IP: {ip_address}...")
            response = requests.get(endpoint, headers=self.headers, timeout=8.0)
            
            if response.status_code == 200:
                data = response.json().get("data", {}).get("attributes", {})
                stats = data.get("last_analysis_stats", {})
                
                malicious = stats.get("malicious", 0)
                total_engines = sum(stats.values()) or 1
                risk_score = int((malicious / total_engines) * 100) if malicious > 0 else 0
                
                # Boost score if flagged by major vendors
                if malicious >= 5:
                    risk_score = max(risk_score, 85)

                return {
                    "source": "VirusTotal v3",
                    "status": "SUCCESS",
                    "mode": "LIVE_API",
                    "target_ip": ip_address,
                    "reputation_score": data.get("reputation", 0),
                    "risk_score_100": risk_score,
                    "analysis_stats": {
                        "malicious": malicious,
                        "suspicious": stats.get("suspicious", 0),
                        "harmless": stats.get("harmless", 0),
                        "undetected": stats.get("undetected", 0)
                    },
                    "country": data.get("country", "Unknown"),
                    "owner_as": data.get("as_owner", "Unknown ASN"),
                    "last_modification": data.get("last_modification_date", time.time()),
                    "query_latency_ms": round((time.time() - start_time) * 1000, 2)
                }
            elif response.status_code == 429:
                logger.warning("[RATE-LIMIT] VirusTotal rate limit exceeded. Reverting to fallback.")
                return self._generate_fallback_report(ip_address, start_time, rate_limited=True)
            else:
                logger.error(f"[API-ERROR] VirusTotal returned status {response.status_code}: {response.text}")
                return self._generate_fallback_report(ip_address, start_time, error_code=response.status_code)
                
        except requests.exceptions.RequestException as e:
            logger.error(f"[NETWORK-ERROR] VirusTotal request failed: {str(e)}")
            return self._generate_fallback_report(ip_address, start_time, error_msg=str(e))

    def _generate_fallback_report(self, ip: str, start_time: float, rate_limited: bool = False, error_code: int = 0, error_msg: str = "") -> Dict[str, Any]:
        """Generates industry-realistic deterministic data when offline or in demo mode."""
        # Use IP hash to produce consistent deterministic results for the same IP
        hash_val = sum(ord(c) for c in ip)
        is_bad = "185.220" in ip or "141.98" in ip or (hash_val % 3 == 0)
        
        malicious_count = (hash_val % 18) + 8 if is_bad else 0
        risk_score = (malicious_count * 4) + 15 if is_bad else 5
        risk_score = min(risk_score, 98)

        return {
            "source": "VirusTotal v3 (Simulation Model)",
            "status": "FALLBACK_SUCCESS",
            "mode": "SIMULATION_FALLBACK",
            "target_ip": ip,
            "reputation_score": -35 if is_bad else 12,
            "risk_score_100": risk_score,
            "analysis_stats": {
                "malicious": malicious_count,
                "suspicious": 2 if is_bad else 0,
                "harmless": 68 - malicious_count,
                "undetected": 15
            },
            "country": "RU" if is_bad else "US",
            "owner_as": "Rostelecom PJSC" if is_bad else "Cloudflare, Inc.",
            "note": "To enable Live Global Threat API mode, add your free API key in backend/.env",
            "rate_limited": rate_limited,
            "error_code": error_code,
            "query_latency_ms": round((time.time() - start_time) * 1000, 2)
        }
