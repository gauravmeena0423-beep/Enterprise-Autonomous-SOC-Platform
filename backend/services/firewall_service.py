# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — PERIMETER FIREWALL & ROUTING SERVICE
# ==============================================================================
# Module: backend/services/firewall_service.py
# Layer Mapping: Section 02 (Perimeter Defense) & Section 05 (Cloud Security)
# Description: Manages Access Control Lists (ACLs), perimeter routing policies,
#              inbound/outbound traffic filtering, and zero-trust cloud gateways.
# ==============================================================================

import os
import time
import uuid
import subprocess

class FirewallService:
    def __init__(self):
        # In-memory Enterprise ACL Database
        self.acl_rules = [
            {
                "id": "ACL-101",
                "priority": 100,
                "action": "DENY",
                "protocol": "TCP",
                "source": "185.220.101.0/24",
                "dest_port": "Any",
                "description": "Block Known Tor Exit Nodes (Threat Intel Vault)",
                "enabled": True,
                "hits": 1420,
                "created_at": "2026-07-01 08:30:00"
            },
            {
                "id": "ACL-102",
                "priority": 110,
                "action": "DENY",
                "protocol": "ICMP",
                "source": "Any",
                "dest_port": "N/A",
                "description": "Prevent External ICMP Ping Flood & Reconnaissance",
                "enabled": True,
                "hits": 89,
                "created_at": "2026-07-01 09:15:00"
            },
            {
                "id": "ACL-103",
                "priority": 200,
                "action": "ALLOW",
                "protocol": "TCP",
                "source": "192.168.10.0/24",
                "dest_port": "443",
                "description": "Allow Internal SOC Subnet HTTPS Traffic to WAF",
                "enabled": True,
                "hits": 45120,
                "created_at": "2026-07-02 11:00:00"
            },
            {
                "id": "ACL-104",
                "priority": 250,
                "action": "ALLOW",
                "protocol": "TCP",
                "source": "127.0.0.1",
                "dest_port": "5000",
                "description": "Allow Local Host REST API Engine & Dashboard",
                "enabled": True,
                "hits": 9840,
                "created_at": "2026-07-03 14:20:00"
            },
            {
                "id": "ACL-105",
                "priority": 500,
                "action": "DENY",
                "protocol": "TCP",
                "source": "Any",
                "dest_port": "3389",
                "description": "Block Unauthorized RDP External Access Attempt",
                "enabled": True,
                "hits": 312,
                "created_at": "2026-07-04 16:45:00"
            }
        ]
        
        # Cloud Zero-Trust Gateway Nodes (§05)
        self.cloud_gateways = [
            {
                "node_id": "CGW-US-EAST-1",
                "provider": "AWS Hybrid Fabric",
                "ip": "52.84.192.14",
                "status": "ONLINE",
                "waf_mode": "BLOCKING",
                "ddos_mitigation": "ACTIVE (Cloudflare Armor)",
                "latency_ms": 14.2,
                "active_tunnels": 3
            },
            {
                "node_id": "CGW-EU-WEST-1",
                "provider": "Azure Security Edge",
                "ip": "20.102.44.89",
                "status": "ONLINE",
                "waf_mode": "BLOCKING",
                "ddos_mitigation": "ACTIVE (Azure Shield)",
                "latency_ms": 88.5,
                "active_tunnels": 2
            },
            {
                "node_id": "CGW-LOCAL-FORTRESS",
                "provider": "Host Windows Defender Edge",
                "ip": "127.0.0.1",
                "status": "ONLINE",
                "waf_mode": "STRICT",
                "ddos_mitigation": "LOCAL FIREWALL FILTER",
                "latency_ms": 0.5,
                "active_tunnels": 1
            }
        ]

    def get_status(self) -> dict:
        """Returns overall perimeter firewall and gateway status."""
        total_rules = len(self.acl_rules)
        active_rules = sum(1 for r in self.acl_rules if r["enabled"])
        total_blocks = sum(r["hits"] for r in self.acl_rules if r["action"] == "DENY")
        
        return {
            "status": "OPTIMAL",
            "firewall_engine": "pfSense & Windows Native Hybrid Inspection",
            "total_acl_rules": total_rules,
            "active_acl_rules": active_rules,
            "packets_blocked_24h": total_blocks,
            "inspection_mode": "Deep Packet Inspection (DPI) + Stateful",
            "default_policy": "DROP ALL INBOUND / STRICT OUTBOUND",
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }

    def get_rules(self) -> list:
        """Returns sorted list of ACL rules by priority."""
        return sorted(self.acl_rules, key=lambda x: x["priority"])

    def add_rule(self, action: str, protocol: str, source: str, dest_port: str, description: str) -> dict:
        """Adds a new custom ACL rule to the perimeter firewall."""
        new_id = f"ACL-{int(time.time()) % 10000}"
        # Determine priority automatically (lower priority integer = evaluated earlier)
        new_priority = max([r["priority"] for r in self.acl_rules], default=100) + 10
        
        new_rule = {
            "id": new_id,
            "priority": new_priority,
            "action": action.upper(),
            "protocol": protocol.upper(),
            "source": source.strip() or "Any",
            "dest_port": str(dest_port).strip() or "Any",
            "description": description.strip() or "Custom User Defined Firewall Rule",
            "enabled": True,
            "hits": 0,
            "created_at": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        
        self.acl_rules.append(new_rule)
        return {"status": "SUCCESS", "message": f"Rule {new_id} added successfully.", "rule": new_rule}

    def toggle_rule(self, rule_id: str) -> dict:
        """Toggles an ACL rule enabled/disabled state."""
        for r in self.acl_rules:
            if r["id"] == rule_id:
                r["enabled"] = not r["enabled"]
                state = "ENABLED" if r["enabled"] else "DISABLED"
                return {"status": "SUCCESS", "message": f"Rule {rule_id} is now {state}.", "enabled": r["enabled"]}
        return {"status": "ERROR", "message": f"Rule {rule_id} not found."}

    def get_routing_table(self) -> list:
        """Returns network routing policies and gateway metrics."""
        return [
            {"destination": "0.0.0.0/0", "gateway": "192.168.10.1 (pfSense Master)", "interface": "WAN-ETH0", "metric": 10, "type": "Default Route"},
            {"destination": "192.168.10.0/24", "gateway": "0.0.0.0 (On-Link)", "interface": "LAN-SOC-BR0", "metric": 5, "type": "Connected SOC Subnet"},
            {"destination": "10.200.0.0/16", "gateway": "192.168.10.254 (IPSec VPN Gateway)", "interface": "TUN-AZURE-01", "metric": 20, "type": "Cloud Zero-Trust Tunnel"},
            {"destination": "127.0.0.0/8", "gateway": "0.0.0.0 (On-Link)", "interface": "LOOPBACK-LO0", "metric": 1, "type": "Host Local Interface"}
        ]

    def get_cloud_gateways(self) -> list:
        """Returns Section 05 Cloud Architecture Zero-Trust Gateway status."""
        return self.cloud_gateways
