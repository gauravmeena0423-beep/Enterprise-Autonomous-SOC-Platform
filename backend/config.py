# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — MASTER CONFIGURATION LOADER
# ==============================================================================
# Module: backend/config.py
# Description: Production-grade secrets management, CORS policies, and
#              environment configuration for the Python API backend.
# ==============================================================================

import os
from dotenv import load_dotenv

# Load variables from .env file if present
load_dotenv()

class Config:
    """Master configuration class for Enterprise SOC Platform API."""
    APP_NAME = "Enterprise Autonomous SOC & DFIR Command Center"
    VERSION = "v2.0-PROD"
    PORT = int(os.getenv("PORT", 5000))
    DEBUG = os.getenv("FLASK_DEBUG", "False").lower() == "true"
    ENV = os.getenv("FLASK_ENV", "production")
    
    # CORS policy allowing physical host browser to communicate with API
    CORS_ORIGINS = ["*", "http://localhost", "http://127.0.0.1", "http://localhost:3000"]
    
    # API Secret Keys (§16, §17, §18)
    VIRUSTOTAL_API_KEY = os.getenv("VIRUSTOTAL_API_KEY", "")
    ABUSEIPDB_API_KEY = os.getenv("ABUSEIPDB_API_KEY", "")
    SHODAN_API_KEY = os.getenv("SHODAN_API_KEY", "")
    GOOGLE_SAFE_BROWSING_KEY = os.getenv("GOOGLE_SAFE_BROWSING_KEY", "")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    WHOIS_API_KEY = os.getenv("WHOIS_API_KEY", "")

    # Aliases for enrichment_service.py compatibility
    VT_KEY = VIRUSTOTAL_API_KEY
    ABUSE_KEY = ABUSEIPDB_API_KEY
    SHODAN_KEY = SHODAN_API_KEY

    @classmethod
    def has_real_vt_key(cls):
        return bool(cls.VT_KEY and "your_" not in cls.VT_KEY.lower() and len(cls.VT_KEY) > 20)

    @classmethod
    def has_real_abuse_key(cls):
        return bool(cls.ABUSE_KEY and "your_" not in cls.ABUSE_KEY.lower() and len(cls.ABUSE_KEY) > 20)

    @classmethod
    def has_real_shodan_key(cls):
        return bool(cls.SHODAN_KEY and "your_" not in cls.SHODAN_KEY.lower() and len(cls.SHODAN_KEY) > 15)

    # Virtual Machine Cluster IPs (§01, §06, §14)
    VM1_FIREWALL_IP = os.getenv("VM1_FIREWALL_IP", "192.168.10.1")
    VM2_SIEM_IP = os.getenv("VM2_SIEM_IP", "192.168.10.100")
    VM3_HONEYPOT_IP = os.getenv("VM3_HONEYPOT_IP", "192.168.10.101")
    
    # SOAR SLA Targets (§12)
    SOAR_MAX_CONTAINMENT_SLA_SECONDS = float(os.getenv("SOAR_SLA_SECONDS", 15.0))
    
    @classmethod
    def get_summary(cls):
        return {
            "app": cls.APP_NAME,
            "version": cls.VERSION,
            "port": cls.PORT,
            "live_threat_api_enabled": cls.has_real_vt_key(),
            "cluster_nodes": [cls.VM1_FIREWALL_IP, cls.VM2_SIEM_IP, cls.VM3_HONEYPOT_IP]
        }

# Alias for backwards compatibility
SOCConfig = Config
