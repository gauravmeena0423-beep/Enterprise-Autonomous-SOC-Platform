#!/usr/bin/env python3
# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — SOAR BLOCKLIST SYNCHRONIZER DAEMON
# ==============================================================================
# File: vm1_firewall_edge/scripts/sync_soar_blocklist.py
# Target Layer: Section 02 (Perimeter Defense) & Section 12 (SOAR Containment)
# Description: Continuous synchronization daemon that polls the Python backend API
#              for quarantined IPs and updates the pfSense firewall alias table.
# ==============================================================================

import os
import time
import json
import logging
import urllib.request
import subprocess

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] [SOC-Sync] %(message)s")
logger = logging.getLogger("SOC-Blocklist-Sync")

SOC_API_URL = os.getenv("SOC_API_URL", "http://192.168.10.100:5000/api/soar/playbooks")
ALIAS_TABLE_NAME = "SOC_AUTOMATED_BLOCKLIST"
POLL_INTERVAL_SECONDS = 10

def get_active_blocked_ips():
    """Fetches currently blocked IPs from the SOC Command Center API."""
    try:
        req = urllib.request.Request(SOC_API_URL, headers={"Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=5) as response:
            data = json.loads(response.read().decode())
            # Extract IPs from active playbooks or containment records
            blocked_ips = set()
            for pb in data.get("playbooks", []):
                if pb.get("status") == "Active" and "block" in pb.get("name", "").lower():
                    # Extract target IP from parameters if present
                    for action in pb.get("actions", []):
                        if "target_ip" in action.get("parameters", {}):
                            blocked_ips.add(action["parameters"]["target_ip"])
            return list(blocked_ips)
    except Exception as e:
        logger.warning(f"Failed to poll SOC API at {SOC_API_URL}: {str(e)}")
        # Fallback to local hardcoded seeds if network unreachable
        return ["185.220.101.45", "141.98.11.23"]

def update_pfsense_table(ip_list):
    """Updates the FreeBSD pfctl firewall alias table directly."""
    if not ip_list:
        return
    logger.info(f"Synchronizing {len(ip_list)} IPs to pfSense table <{ALIAS_TABLE_NAME}>...")
    try:
        # Check if running on FreeBSD/pfSense with pfctl available
        if os.path.exists("/sbin/pfctl"):
            for ip in ip_list:
                cmd = ["/sbin/pfctl", "-t", ALIAS_TABLE_NAME, "-T", "add", ip]
                subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            logger.info("Successfully updated pfctl memory table.")
        else:
            logger.info(f"[DEV-MODE] Simulated pfctl addition for IPs: {ip_list}")
    except Exception as e:
        logger.error(f"Error executing pfctl command: {str(e)}")

def main():
    logger.info("Starting SOAR Blocklist Synchronization Daemon...")
    while True:
        blocked_ips = get_active_blocked_ips()
        if blocked_ips:
            update_pfsense_table(blocked_ips)
        time.sleep(POLL_INTERVAL_SECONDS)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger.info("Synchronization daemon stopped by operator.")
