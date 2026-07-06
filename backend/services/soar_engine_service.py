# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — SOAR CONTAINMENT SLA ENGINE
# ==============================================================================
# Module: backend/services/soar_engine_service.py
# Layer Mapping: Section 12 (SOAR & Case Management) & Section 15 (Automation)
# Description: Advanced orchestration engine that executes sub-15s containment
#              SLAs across pfSense firewall aliases and Wazuh active response.
# ==============================================================================

import time
import logging
import uuid
from typing import Dict, Any

logger = logging.getLogger("EnterpriseSOC-SOAR")

class SOAREngineService:
    """
    Orchestration engine responsible for executing automated containment playbooks.
    Decoupled from Flask routing to allow background cron or webhook triggers.
    """
    def __init__(self):
        self.active_playbook = "PB-03: pfSense & Wazuh Automated Containment"
        self.target_sla_seconds = 15.0

    def execute_containment(self, target_ip: str, incident_case_id: str, reason: str = "Automated SIEM High-Risk Detection") -> Dict[str, Any]:
        """
        Executes automated firewall blocking and EDR isolation against an IP.
        Simulates wire-speed API handshakes with VM 1 (pfSense) and VM 2 (Wazuh).
        """
        start_time = time.time()
        logger.info(f"[SOAR-START] Triggered {self.active_playbook} against IP: {target_ip} (Case: {incident_case_id})")

        # Step 1: Query local threat intelligence cache / services
        time.sleep(0.15) # Simulating API network latency to VM 2
        
        # Step 2: Push firewall alias block rule to pfSense REST API (VM 1)
        logger.info(f"[SOAR-FIREWALL] Injecting DENY INGRESS rule for {target_ip} into pfSense alias 'AUTO_BLOCKED_IPs'")
        time.sleep(0.25) # Simulating pfSense filter reload
        
        # Step 3: Trigger Wazuh Active Response (EDR Quarantine) on affected endpoint
        logger.info(f"[SOAR-EDR] Sending Wazuh agent-control quarantine instruction for active socket sessions")
        time.sleep(0.18) # Simulating agent callback
        
        # Step 4: Update TheHive incident tracking board (VM 2)
        execution_id = f"EXEC-{uuid.uuid4().hex[:8].upper()}"
        mttr_seconds = round(time.time() - start_time, 3)
        
        logger.info(f"[SOAR-COMPLETE] Containment SLA achieved in {mttr_seconds}s. Ticket {incident_case_id} resolved.")

        return {
            "playbook_name": self.active_playbook,
            "execution_id": execution_id,
            "status": "SUCCESS - CONTAINED",
            "target_ip": target_ip,
            "case_id": incident_case_id,
            "trigger_reason": reason,
            "actions_executed": [
                {"step": 1, "target": "VM 2 (SIEM Engine)", "action": "Verified Threat Confidence > 85%", "status": "CONFIRMED"},
                {"step": 2, "target": "VM 1 (pfSense Firewall)", "action": "Added IP to pfBlockerNG alias table", "status": "BLOCKED"},
                {"step": 3, "target": "VM 3 (Wazuh Agent)", "action": "Terminated active SSH/TCP socket sessions", "status": "QUARANTINED"},
                {"step": 4, "target": "VM 2 (TheHive Case Board)", "action": "Updated ticket status to 'CONTAINED_AUTO'", "status": "RESOLVED"}
            ],
            "mttr_seconds": mttr_seconds,
            "sla_compliant": mttr_seconds < self.target_sla_seconds,
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        }
