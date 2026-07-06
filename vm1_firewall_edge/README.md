# 🛡️ VM 1: pfSense Firewall Gateway & Suricata IDS Edge

## 1. Architectural Overview
**VM 1 (`vm1_firewall_edge`)** serves as the primary external boundary and inline traffic inspection engine for the entire 28-layer Autonomous SOC Fortress. Sitting at the perimeter between the untrusted internet and the internal virtual subnet (`192.168.10.0/24`), VM 1 enforces sub-millisecond network drop policies and high-speed intrusion detection.

```text
       [ UNTRUSTED INTERNET ]
                 │ (WAN: DHCP / Public IP)
   ┌─────────────▼─────────────┐
   │    VM 1: pfSense Gateway  │
   │  ┌─────────────────────┐  │
   │  │  Suricata IDS/IPS   │  │ ──(Eve JSON Syslog / CEF)──> [ VM 2: Wazuh SIEM Brain ]
   │  │  (Eve JSON / Rules) │  │                                 (192.168.10.100:514)
   │  └─────────────────────┘  │
   │  ┌─────────────────────┐  │
   │  │  pfSense Firewall   │ <──(SOAR REST API Block Push)── [ Section 12 SOAR Playbooks ]
   │  │  (Alias Tables)     │  │                                 (15s SLA Automated Containment)
   │  └─────────────────────┘  │
   └─────────────┬─────────────┘
                 │ (LAN: 192.168.10.1/24)
       [ INTERNAL SOC SUBNET ]
  (VM 2 SIEM, VM 3 Honeypot, Endpoints)
```

## 2. Core Capabilities
1. **Inline Suricata 7.x IDS/IPS:**
   - Inspects all ingress and egress packets across WAN and LAN interfaces.
   - Outputs structured EVE JSON logs (`/var/log/suricata/eve.json`) streamed directly to VM 2 Logstash/Wazuh SIEM.
   - Loads custom detection rules from `detections/suricata/` and Emerging Threats (ET-Open).
2. **Automated SOAR Blocklist Integration:**
   - Maintains an immutable firewall alias table named `SOC_AUTOMATED_BLOCKLIST`.
   - Listens to Shuffle SOAR containment webhooks (`pb_01_pfsense_ip_block.json`) to drop malicious IPs within 15 seconds of SIEM detection.
3. **Telemetry & Audit Logging:**
   - Forwards real-time pfSense firewall drop events via remote syslog (RFC 5424) to `192.168.10.100:514`.

## 3. Directory Structure
- `pfsense_config/config.xml`: Enterprise pfSense configuration template with VLANs, NAT, and firewall rules.
- `suricata_ids/suricata.yaml`: Production Suricata configuration optimized for high-throughput packet inspection.
- `suricata_ids/rules/local.rules`: SOC custom signatures for drop/alert enforcement.
- `scripts/deploy_pfsense_suricata.sh`: Automated setup script for FreeBSD/pfSense Suricata package configuration.
- `scripts/sync_soar_blocklist.py`: Continuous synchronization daemon linking Python SOC API to pfSense alias tables.
