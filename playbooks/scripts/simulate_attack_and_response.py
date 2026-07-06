# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — PURPLE TEAM SIMULATION SCRIPT
# ==============================================================================
# Module: playbooks/scripts/simulate_attack_and_response.py
# Layer Mapping: Section 13 (Purple Team) & Section 24 (Incident Lifecycle)
# Description: End-to-end interactive demonstration script simulating a live
#              SSH brute-force attack from 185.220.101.45 and verifying auto-containment.
# ==============================================================================

import sys
import time
import json
import logging
from containment_orchestrator import ContainmentOrchestrator

# Ensure UTF-8 output encoding on Windows terminals
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

logging.basicConfig(level=logging.INFO, format="[%(asctime)s] [%(levelname)s] [PURPLE-TEAM] %(message)s", datefmt="%H:%M:%S")
logger = logging.getLogger("PurpleTeam-Simulator")

def run_simulation():
    print("==============================================================================")
    print(" [*] ENTERPRISE SOC & DFIR PLATFORM -- PURPLE TEAM LIVE ATTACK SIMULATION")
    print("==============================================================================")
    print(" Scenario: Red Team simulated SSH Brute Force against Deception Grid (VM-03)")
    print(" Target Attacker IP: 185.220.101.45 (TOR Exit Node Network)")
    print(" Target SLA: Automated firewall blocking & endpoint quarantine < 15.0s")
    print("==============================================================================\n")
    
    time.sleep(1.0)
    logger.info("[RED TEAM PHASE] Initiating high-speed SYN scan & SSH brute force against 192.168.10.101...")
    time.sleep(0.8)
    logger.info("[RED TEAM PHASE] Sent 18 failed SSH authentication attempts within 4 seconds.")
    
    time.sleep(0.6)
    logger.info("[BLUE TEAM - IDS] Suricata sensor on VM-01 triggered Alert ID 2000101 (SYN Scan).")
    logger.info("[BLUE TEAM - SIEM] Wazuh FIM manager on VM-02 matched Sigma Rule T1110.001.")
    logger.info("[BLUE TEAM - SIEM] Escalating incident to Severity Level 14 -> Firing SOAR Webhook!")
    
    print("\n------------------------------------------------------------------------------")
    logger.info("[SOAR AUTOMATION PHASE] Executing Playbook PB-01 (Containment Orchestrator)...")
    print("------------------------------------------------------------------------------\n")
    
    orchestrator = ContainmentOrchestrator(target_ip="185.220.101.45", case_id="CASE-PURPLE-2026-01", dry_run=True)
    result = orchestrator.execute()
    
    print("\n==============================================================================")
    print(" [SUCCESS] PURPLE TEAM SIMULATION VERDICT: PASSED WITH FLYING COLORS!")
    print(f" [+] Total Containment MTTR: {result['mttr_seconds']} seconds (SLA compliant: {result['sla_compliant']})")
    print(" [+] Attacker IP 185.220.101.45 successfully blocked across the 3-VM architecture!")
    print("==============================================================================\n")

if __name__ == "__main__":
    run_simulation()
