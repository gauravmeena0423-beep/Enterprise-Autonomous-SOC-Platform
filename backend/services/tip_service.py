# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — THREAT INTELLIGENCE PLATFORM (TIP) SERVICE
# ==============================================================================
# Module: backend/services/tip_service.py
# Layer Mapping: Section 09 (Threat Intelligence Platform)
# Description: Personal Cyber Blacklist & IOC Vault. Manages custom blocked IPs,
#              malicious file hashes (SHA-256), and attacker domain names for
#              instant network-wide defense and local firewall enforcement.
# ==============================================================================

import time
from typing import Dict, Any, List

class TIPService:
    """Manages custom personal threat blocklists and IOC indicators."""
    
    # In-memory persistent IOC vault for personal monitoring
    _IOC_VAULT: List[Dict[str, Any]] = [
        {
            "id": "IOC-001",
            "type": "IP_ADDRESS",
            "value": "185.220.101.45",
            "threat_actor": "TOR Exit Node / SSH Scanner",
            "severity": "CRITICAL",
            "added_date": "2026-07-04",
            "status": "BLOCKED_ACTIVE"
        },
        {
            "id": "IOC-002",
            "type": "IP_ADDRESS",
            "value": "141.98.11.23",
            "threat_actor": "Mirai Botnet / Scanner",
            "severity": "HIGH",
            "added_date": "2026-07-04",
            "status": "BLOCKED_ACTIVE"
        },
        {
            "id": "IOC-003",
            "type": "FILE_HASH_SHA256",
            "value": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
            "threat_actor": "Obfuscated PHP Webshell",
            "severity": "CRITICAL",
            "added_date": "2026-07-05",
            "status": "QUARANTINED"
        },
        {
            "id": "IOC-004",
            "type": "DOMAIN_NAME",
            "value": "malicious-update-server.ru",
            "threat_actor": "Cobalt Strike C2 Beacon",
            "severity": "CRITICAL",
            "added_date": "2026-07-05",
            "status": "DNS_SINKHOLED"
        }
    ]

    @classmethod
    def get_all_iocs(cls) -> List[Dict[str, Any]]:
        """Returns all registered personal threat indicators."""
        return cls._IOC_VAULT

    @classmethod
    def add_ioc(cls, ioc_type: str, value: str, actor: str, severity: str) -> Dict[str, Any]:
        """Registers a new personal threat indicator into the blocklist vault."""
        new_id = f"IOC-{len(cls._IOC_VAULT) + 1:03d}"
        new_entry = {
            "id": new_id,
            "type": ioc_type.upper(),
            "value": value.strip(),
            "threat_actor": actor.strip() or "Custom Personal Blacklist",
            "severity": severity.upper(),
            "added_date": time.strftime("%Y-%m-%d"),
            "status": "BLOCKED_ACTIVE" if "IP" in ioc_type.upper() or "DOMAIN" in ioc_type.upper() else "QUARANTINED"
        }
        cls._IOC_VAULT.insert(0, new_entry)
        return {"status": "SUCCESS", "message": f"Added {ioc_type} '{value}' to Personal Threat Blocklist!", "entry": new_entry}

    @classmethod
    def delete_ioc(cls, ioc_id: str) -> Dict[str, Any]:
        """Removes an IOC from the active blocklist."""
        initial_len = len(cls._IOC_VAULT)
        cls._IOC_VAULT = [item for item in cls._IOC_VAULT if item["id"] != ioc_id]
        if len(cls._IOC_VAULT) < initial_len:
            return {"status": "SUCCESS", "message": f"Removed indicator {ioc_id} from blocklist."}
        return {"status": "ERROR", "message": f"Indicator ID {ioc_id} not found."}
