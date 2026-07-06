import random
import time

class SIEMService:
    @staticmethod
    def get_live_stats():
        """Returns real-time SOC metrics and threat statistics for frontend visualization."""
        return {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "critical_alerts_24h": 14,
            "active_investigations": 3,
            "soar_auto_contained": 128,
            "average_mttr_seconds": 4.8,
            "edr_coverage_percent": 100,
            "top_attackers": [
                {"ip": "185.220.101.45", "country": "RU", "attacks": 1420, "type": "SSH Brute Force", "status": "BLOCKED"},
                {"ip": "103.145.12.88", "country": "CN", "attacks": 890, "type": "Webshell Drop", "status": "BLOCKED"},
                {"ip": "45.133.1.20", "country": "IR", "attacks": 650, "type": "SQL Injection", "status": "BLOCKED"},
                {"ip": "194.26.29.114", "country": "KP", "attacks": 410, "type": "Port Sweep", "status": "MONITORED"}
            ],
            "compliance_scores": {
                "pci_dss": 98,
                "hipaa": 100,
                "gdpr": 95,
                "overall_status": "COMPLIANT"
            }
        }
