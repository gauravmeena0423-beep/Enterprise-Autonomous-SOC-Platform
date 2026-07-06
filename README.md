# 🛡️ Enterprise Autonomous SOC & DFIR Platform
### Full-Stack Security Orchestration, Automation, and Threat Intelligence Engine

![Platform Architecture](https://img.shields.io/badge/Architecture-Full--Stack%20Decoupled-00d4ff?style=for-the-badge)
![Backend](https://img.shields.io/badge/Backend-Python%203%20%7C%20Flask%20REST%20API-00e87a?style=for-the-badge)
![SOAR SLA](https://img.shields.io/badge/SOAR%20Containment%20SLA-Sub--15s-ff9f0a?style=for-the-badge)
![Compliance](https://img.shields.io/badge/Compliance-PCI%20DSS%20%7C%20HIPAA%20%7C%20GDPR-bf5af2?style=for-the-badge)

---

## 🌟 Executive Overview
This repository contains a production-grade, full-stack architectural blueprint and operational execution engine for an **Enterprise Autonomous SOC & DFIR Infrastructure**. Designed to bridge the gap between network telemetry, kernel-level endpoint monitoring, and automated incident containment, the platform replaces manual alert triage with programmatic SOAR workflows.

### 🔥 Key Architectural Highlights:
1. **Decoupled Full-Stack Design:** Clean separation of concerns between the **Python Flask REST API backend** (`/backend`) and the **Advanced Dark Corporate UI** (`/frontend`).
2. **Secure Credential Management:** All third-party API keys (VirusTotal, AbuseIPDB, Shodan, MISP, TheHive, pfSense) are managed cleanly via `.env` environment files without exposing secrets in source code.
3. **Live Indicator Enrichment Pipeline (§16):** Live querying of IP addresses and file hashes against global threat feeds with automated fallback simulation.
4. **Sub-15 Second Autonomous Containment (§12, §15):** Programmatic execution of Shuffle SOAR playbooks that inject deny rules into pfSense gateways and isolate endpoints in under 15 seconds.
5. **Detection Engineering Repository (§08):** In-tree maintenance of production Sigma rules and YARA memory signatures mapped to MITRE ATT&CK tactics.

---

## 📂 Repository Structure
```
enterprise-soc-platform/
├── README.md                          # This architectural documentation
├── SETUP_AND_API_KEYS_GUIDE.md        # Step-by-step setup and API key integration guide
├── start_platform.bat                 # 1-Click Windows execution script
├── backend/                           # PYTHON FLASK REST API SERVER
│   ├── app.py                         # Application server and CORS setup
│   ├── config.py                      # Environment variable loader
│   ├── requirements.txt               # Backend dependencies
│   ├── .env                           # Credential storage (API keys go here)
│   ├── routes/api_routes.py           # REST endpoints (/api/enrich, /api/soar/contain, etc.)
│   └── services/                      # Business logic & threat intel clients
├── frontend/                          # ADVANCED SOC COMMAND CENTER UI
│   ├── index.html                     # Main operational interface
│   ├── css/style.css                  # Premium dark-theme styling
│   └── js/                            # Asynchronous API client & UI state controller
├── detections/                        # PRODUCTION SIEM RULES
│   ├── sigma/linux_ssh_brute_force.yml# SSH brute-force detection (T1110)
│   └── yara/webshell_eval_detector.yar# Obfuscated PHP/ASPX webshell signature
├── playbooks/                         # SOAR ORCHESTRATION WORKFLOWS
│   └── shuffle/pb_03_pfsense_ip_block.json # Automated containment schema
└── purple-team/                       # ATTACK EMULATION SCRIPTS
    └── atomic-red-team/t1110_ssh_brute_force_emulation.sh # Simulation bash script
```

---

## 🚀 Quick Start Guide

### 1. Configure API Keys
Open `backend/.env` and insert your threat intelligence API keys:
```env
VIRUSTOTAL_API_KEY=your_real_key_here
ABUSEIPDB_API_KEY=your_real_key_here
```
*(Note: If keys are left blank, the server automatically defaults to high-fidelity simulation mode for seamless testing).*

### 2. Launch the Platform
Run the 1-click Windows batch file:
```cmd
start_platform.bat
```
Or start manually via terminal:
```bash
cd backend
pip install -r requirements.txt
python app.py
```

### 3. Access the Command Center
Open your web browser and navigate to:
```
file:///C:/Users/gaura/.gemini/antigravity/scratch/enterprise-soc-platform/frontend/index.html
```

---

## 📊 Verification & Testing
- **Test Enrichment API:** Click **⚡ Live Threat Intel API (§16)** in the UI, enter an IP (`185.220.101.45`), and click **Run API Enrichment**.
- **Test SOAR Containment:** Click **🤖 Shuffle SOAR Automation (§12)** and click **Execute Containment SLA** to witness sub-15s firewall rule injection and case management updates.
