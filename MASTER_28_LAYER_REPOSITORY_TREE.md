# 🏛️ MASTER ENTERPRISE SOC & DFIR REPOSITORY ARCHITECTURE
## 28-Layer Full-Stack Modular Directory Tree & Virtual Machine Mapping

> **Executive Statement:** This repository follows a strict **Decoupled Modular Architecture**. Zero code is mixed between layers. Frontend UI components, Python backend services, SIEM detection rules, SOAR playbooks, and Virtual Machine configuration artifacts reside in independent, strictly separated directory trees.

---

## 🌲 COMPLETE 28-LAYER MODULAR DIRECTORY TREE

```
enterprise-soc-platform/
│
├── 📜 README.md                                   ← Master Project Documentation (§26)
├── 📖 SETUP_AND_API_KEYS_GUIDE.md                 ← API Credentials & Setup Instructions (§16)
├── ⚡ start_platform.bat                          ← 1-Click Windows Launcher (Host OS)
├── 📊 Enterprise_3VM_Lab_Architecture_HR_PPT.pptx ← 12-Slide HR Presentation (§26)
│
├── 🐍 backend/                                    ← [HOST LAPTOP] PYTHON REST API SERVER
│   ├── app.py                                     ← Application Server & CORS Initialization
│   ├── config.py                                  ← Secrets & Environment Variable Loader
│   ├── requirements.txt                           ← Python Dependencies (flask, requests, dotenv)
│   ├── .env.example                               ← Template for API Credentials
│   ├── .env                                       ← 🔐 REAL API KEYS (VirusTotal, AbuseIPDB, Shodan)
│   ├── routes/                                    ← SEPARATED API ROUTE DEFINITIONS
│   │   ├── __init__.py
│   │   ├── health_routes.py                       ← GET /api/health
│   │   ├── stats_routes.py                        ← GET /api/stats (§06 SIEM Metrics)
│   │   ├── enrichment_routes.py                   ← GET /api/enrich (§16 Threat Intel API)
│   │   └── soar_routes.py                         ← POST /api/soar/contain (§12 SOAR Webhook)
│   └── services/                                  ← SEPARATED BUSINESS LOGIC & API CLIENTS
│       ├── __init__.py
│       ├── virustotal_service.py                  ← VirusTotal v3 REST API Client (§16)
│       ├── abuseipdb_service.py                   ← AbuseIPDB v2 REST API Client (§16)
│       ├── shodan_service.py                      ← Shodan Host Lookup Client (§16)
│       ├── soar_containment_service.py            ← SOAR SLA Execution Engine (§12, §15)
│       └── siem_metrics_service.py                ← Wazuh Telemetry Aggregator (§06, §23)
│
├── 💻 frontend/                                   ← [HOST LAPTOP] DECOUPLED MODULAR WEB UI
│   ├── index.html                                 ← Master Command Center Shell (§23)
│   ├── css/                                       ← STYLESHEET LAYERS
│   │   ├── style.css                              ← Master Dark Corporate Tokens
│   │   ├── layout.css                             ← Sidebar & Grid Layouts
│   │   └── components.css                         ← Cards, Badges, Tables & Buttons
│   ├── js/                                        ← JAVASCRIPT CONTROLLERS
│   │   ├── app.js                                 ← Main UI State & Navigation Controller
│   │   └── api/
│   │       └── api_client.js                      ← Asynchronous REST API Fetch Client
│   └── views/                                     ← 28 SEPARATED MODULAR VIEW TEMPLATES
│       ├── sec_01_network_topology.html           ← Section 01: Network Topology
│       ├── sec_02_perimeter_segmentation.html     ← Section 02: Perimeter & VLAN Segmentation
│       ├── sec_03_iam_active_directory.html       ← Section 03: Identity & Access Management
│       ├── sec_04_endpoint_windows.html           ← Section 04: Endpoint Layer – Windows (Sysmon)
│       ├── sec_05_endpoint_linux.html             ← Section 05: Endpoint Layer – Linux (Auditd)
│       ├── sec_06_siem_log_management.html        ← Section 06: SIEM & Log Management (Wazuh)
│       ├── sec_07_network_security_nsm.html       ← Section 07: Network Security Monitoring (Zeek)
│       ├── sec_08_detection_engineering.html      ← Section 08: Detection Engineering (Sigma/YARA)
│       ├── sec_09_threat_intelligence.html        ← Section 09: Threat Intelligence Platform (MISP)
│       ├── sec_10_vulnerability_management.html   ← Section 10: Vulnerability Management (OpenVAS)
│       ├── sec_11_dfir_forensics.html             ← Section 11: Digital Forensics & IR (Velociraptor)
│       ├── sec_12_soar_case_management.html       ← Section 12: SOAR & Case Management (Shuffle/TheHive)
│       ├── sec_13_purple_team_simulation.html     ← Section 13: Attack Simulation / Purple Team
│       ├── sec_14_deception_honeypots.html        ← Section 14: Deception Technology (Honeypots)
│       ├── sec_15_automation_orchestration.html   ← Section 15: Automation & Orchestration (Ansible)
│       ├── sec_16_indicator_enrichment.html       ← Section 16: Indicator Enrichment Pipeline (Live API)
│       ├── sec_17_email_security.html             ← Section 17: Email Security (DMARC/SPF/DKIM)
│       ├── sec_18_dns_security.html               ← Section 18: DNS Security (Pi-hole/Zeek)
│       ├── sec_19_pki_certificate_auth.html       ← Section 19: PKI / Certificate Authority (mTLS)
│       ├── sec_20_backup_resilience.html          ← Section 20: Backup & Resilience (3-2-1 WORM)
│       ├── sec_21_asset_management_cmdb.html      ← Section 21: Asset Management / CMDB (NetBox)
│       ├── sec_22_compliance_governance.html      ← Section 22: Compliance (PCI DSS, HIPAA, GDPR)
│       ├── sec_23_dashboards_visualization.html   ← Section 23: Dashboards & Visualization (18 Panels)
│       ├── sec_24_incident_lifecycle.html         ← Section 24: Detection → Response → Report Lifecycle
│       ├── sec_25_automated_reporting.html        ← Section 25: Automated Reporting Engine
│       ├── sec_26_documentation_portfolio.html    ← Section 26: Documentation & Portfolio Layer
│       ├── sec_27_phased_build_roadmap.html       ← Section 27: Phased Build Roadmap (15 Phases)
│       └── sec_28_suggested_repo_structure.html   ← Section 28: Suggested Repo Structure
│
├── 🧱 vm1_firewall_edge/                          ← [VM 1] PFSENSE & IDS EDGE CONFIGURATIONS
│   ├── pfsense/
│   │   ├── config-pfsense-vlan-trunk.xml          ← VLAN 10/20/30 Routing Rules (§01, §02)
│   │   └── firewall_alias_rules.json              ← Automated Blocklist Aliases (§02)
│   ├── suricata/
│   │   ├── suricata.yaml                          ← Suricata EVE JSON Logging Config (§07)
│   │   └── custom_et_rules.rules                  ← Custom Emerging Threats Rules (§07)
│   └── dns/
│       └── pihole_custom_regex.list               ← Pi-hole DGA & Sinkhole Policies (§18)
│
├── 🧠 vm2_siem_soar_brain/                        ← [VM 2] CENTRAL SIEM, SOAR & INTEL CORE
│   ├── wazuh/
│   │   ├── ossec.conf                             ← Wazuh Manager Master Config (§06)
│   │   └── decoders/
│   │       ├── 0010-custom_app_decoders.xml       ← Custom Web Application Decoders (§06)
│   │       └── 0015-suricata_eve_decoder.xml      ← Suricata EVE Ingestion Decoder (§07)
│   ├── logstash/
│   │   └── pipeline/
│   │       ├── 01-input-wazuh.conf                ← Logstash Ingestion Pipeline (§06)
│   │       └── 02-filter-geoip.conf               ← MaxMind GeoIP Tagging Pipeline (§16)
│   ├── misp/
│   │   └── feed_sync_cron.sh                      ← Automated MISP IOC Feed Synchronizer (§09)
│   └── thehive/
│       └── case_templates/
│           └── brute_force_triage_template.json   ← Standard Incident Investigation Template (§12)
│
├── 🎯 vm3_target_deception/                       ← [VM 3] HONEYPOT & PURPLE TEAM SANDBOX
│   ├── auditd/
│   │   └── audit.rules                            ← Linux Kernel Syscall Audit Rules (§05)
│   ├── tpot_honeypots/
│   │   ├── docker-compose.yml                     ← T-Pot Multi-Honeypot Cluster (§14)
│   │   ├── cowrie/cowrie.cfg                      ← SSH Brute Force Honeypot Config (§14)
│   │   └── dionaea/dionaea.cfg                    ← SMB/HTTP Malware Trap Config (§14)
│   └── hardening/
│       └── sysctl_security_harden.conf            ← Kernel Hardening Parameters (§15)
│
├── 🛡️ detections/                                 ← [CROSS-PLATFORM] SIEM DETECTION RULES
│   ├── sigma/
│   │   ├── t1110_linux_ssh_brute_force.yml        ← SSH Brute Force Rule (§08)
│   │   ├── t1059_windows_powershell_spawn.yml     ← Malicious PowerShell Rule (§04, §08)
│   │   └── t1071_c2_non_browser_beacon.yml        ← C2 Beaconing Rule (§08)
│   ├── yara/
│   │   ├── webshell_eval_obfuscated.yar           ← PHP/ASPX Webshell Rule (§08)
│   │   └── memory_injection_cobalt.yar            ← Cobalt Strike Memory Payload Rule (§08, §11)
│   └── wazuh_rules/
│       └── local_rules.xml                        ← Custom Wazuh Correlation Logic (§06, §08)
│
├── 🤖 playbooks/                                  ← [AUTOMATION] SOAR & IAAC WORKFLOWS
│   ├── shuffle/
│   │   ├── pb_01_pfsense_ip_block.json            ← Sub-15s Automated IP Block Schema (§12, §15)
│   │   ├── pb_02_virustotal_enrichment.json       ← Automated Alert Enrichment Schema (§16)
│   │   └── pb_03_thehive_case_sync.json           ← Case Creation & SLA Assignment (§12)
│   └── ansible/
│       ├── site.yml                               ← Master Infrastructure Hardening Playbook (§15)
│       ├── roles/
│       │   ├── auditd_deploy/tasks/main.yml       ← Automated Auditd Rollout (§05, §15)
│       │   └── sysmon_deploy/tasks/main.yml       ← Automated Windows Sysmon Rollout (§04, §15)
│       └── inventory/hosts.ini                    ← Enterprise Inventory Targets (§15, §21)
│
└── ⚔️ purple-team/                                ← [VALIDATION] ATTACK EMULATION SCRIPTS
    ├── atomic-red-team/
    │   ├── t1110_ssh_brute_force_emulation.sh     ← Bash Brute Force Emulation (§13)
    │   └── t1059_powershell_encoded_exec.ps1      ← PowerShell Obfuscation Emulation (§04, §13)
    └── caldera/
        └── adversary_profiles/
            └── apt29_emulation_profile.yml        ← Advanced APT Campaign Profile (§13)
```

---

## 🗺️ VIRTUAL MACHINE & HARDWARE NODE MAPPING TABLE

| Directory / Layer | Physical / Virtual Node | Host Operating System | Core Installed Software & Services |
| :--- | :--- | :--- | :--- |
| **`backend/` & `frontend/`** | **Physical Laptop (Host OS)** | Windows 11 / macOS | Python 3.10+, Flask REST API, Modern Web Browser, VS Code / Git |
| **`vm1_firewall_edge/`** | **VM 1 (Network Gateway)** | pfSense 2.7 / FreeBSD | Suricata Inline IPS, pfBlockerNG, Pi-hole DNS Sinkhole, mTLS Edge CA |
| **`vm2_siem_soar_brain/`** | **VM 2 (Central Intelligence)** | Ubuntu Server 22.04 LTS | Wazuh SIEM Manager, Logstash/ELK, Shuffle SOAR, TheHive, MISP Platform |
| **`vm3_target_deception/`** | **VM 3 (Deception & Target)** | Ubuntu Server / T-Pot | Cowrie/Dionaea Honeypots, Auditd Kernel Auditing, Wazuh Agent, Sandbox |
| **`detections/` & `playbooks/`** | **Cross-Platform Git Repo** | Version Controlled | Loaded dynamically into VM 2 (Wazuh/Shuffle) and VM 1 (pfSense) via Ansible |
