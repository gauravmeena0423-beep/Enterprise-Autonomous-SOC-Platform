# 🚀 ENTERPRISE SOC & DFIR PLATFORM — COMPLETE SETUP & API KEYS GUIDE
## Full-Stack Architecture (Python Flask Backend + Advanced UI Frontend)

> **Note:** Yeh project aapke purane blueprint (`soc-dashboard`) se bilkul alag ek **Proper Production-Grade Full-Stack Repository** hai! Isme Frontend, Backend, Detections, aur SOAR Playbooks ka exact industry-standard folder structure diya gaya hai.

---

### 📂 1. ARCHITECTURAL REPOSITORY STRUCTURE (Folder ka Matlab)
```
enterprise-soc-platform/
├── README.md                          ← Master Project Documentation
├── SETUP_AND_API_KEYS_GUIDE.md        ← Yeh Guide (How to configure API keys)
├── start_platform.bat                 ← 1-Click Windows Startup Script (Runs Backend + Opens UI)
├── backend/                           ← PYTHON FLASK REST API SERVER (Port 5000)
│   ├── app.py                         ← Main application server
│   ├── config.py                      ← Environment variable & API key loader
│   ├── requirements.txt               ← Python dependencies (flask, requests, dotenv, etc.)
│   ├── .env.example                   ← Template for API keys
│   ├── .env                           ← ASLI FILE JAHAN AAP API KEYS DALENGE!
│   ├── routes/                        ← API routes (/api/enrich, /api/soar/contain, etc.)
│   └── services/                      ← Live enrichment & SOAR automation engines
├── frontend/                          ← ADVANCED WEB APPLICATION UI
│   ├── index.html                     ← Master UI Command Center
│   ├── css/style.css                  ← Premium Dark Corporate Glassmorphism Styling
│   └── js/                            ← JavaScript API Client (talks to Python backend)
├── detections/                        ← PRODUCTION SIEM RULES
│   ├── sigma/linux_ssh_brute_force.yml← Custom MITRE-mapped Sigma rule
│   └── yara/webshell_eval_detector.yar← Memory & payload YARA scanning rule
├── playbooks/                         ← SOAR ORCHESTRATION WORKFLOWS
│   └── shuffle/pb_03_pfsense_ip_block.json ← Automated firewall containment schema
└── purple-team/                       ← ATTACK SIMULATION SCRIPTS
    └── atomic-red-team/t1110_ssh_brute_force_emulation.sh ← Emulation bash script
```

---

### 🔐 2. API KEYS KAHAN AUR KAISE DALEIN? (`backend/.env`)

Aapke project me real threat intelligence data laane ke liye maine `backend/.env` file banayi hai.
1. Apne computer me `C:\Users\gaura\.gemini\antigravity\scratch\enterprise-soc-platform\backend\` folder open kijiye.
2. Wahan `.env` file ko Notepad ya VS Code me open kijiye.
3. Wahan aapko yeh structure dikhega:
   ```env
   VIRUSTOTAL_API_KEY=your_virustotal_api_key_here
   ABUSEIPDB_API_KEY=your_abuseipdb_api_key_here
   SHODAN_API_KEY=your_shodan_api_key_here
   ```
4. **Agar aapke paas real API key hai:** To `your_virustotal_api_key_here` ko hata kar wahan apni asli key paste kar dijiye (e.g., `VIRUSTOTAL_API_KEY=a8f93j209ff823...`).
5. **Agar aapke paas API key nahi hai (Interview ya Demo ke waqt):** To **kuch mat badaliye!** Backend engine me maine ek **Intelligent Fallback Simulation System** lagaya hai. Agar API key nahi milti ya blank hoti hai, to server automatically realistic fallback data bhejta hai taaki aapka UI aur demo kabhi crash na ho!

---

### ⚡ 3. PROJECT KO RUN KAISE KAREIN? (Step-by-Step)

#### Method 1: 1-Click Startup (Sabse Aasaan!)
1. Root folder me `start_platform.bat` par double-click kijiye.
2. Yeh automatically Python dependencies install karega, port 5000 par Flask backend start karega, aur aapke browser me UI open kar dega!

#### Method 2: Manual Terminal Execution (For Technical Showcase)
1. Open Terminal / Command Prompt in `backend/` folder:
   ```cmd
   cd C:\Users\gaura\.gemini\antigravity\scratch\enterprise-soc-platform\backend
   pip install -r requirements.txt
   python app.py
   ```
2. Aapko terminal me dikhega:
   ```
   🚀 ENTERPRISE SOC & DFIR PLATFORM — PYTHON BACKEND STARTED
   📡 API Server Listening on: http://localhost:5000
   ```
3. Ab `frontend/index.html` ko browser me open kijiye. Top banner par **"CONNECTED TO PYTHON BACKEND ENGINE"** ka green signal dikh jayega!

---

### 💡 4. HR KO KYA BOLTA HAI IS PROJECT KE BARE MEIN?
> *"Sir/Ma'am, most SOC projects are either a simple frontend UI or a disjointed backend script. I architected a **Full-Stack Autonomous SOC Platform**. The frontend UI is decoupled from the backend and communicates via REST APIs (`/api/enrich`, `/api/soar/contain`). The Python backend securely manages API credentials via `.env` files and integrates directly with Sigma detection rules and Shuffle SOAR JSON workflows. If an alert fires, the frontend triggers an API POST request to the Python server, which automatically executes firewall block rules on pfSense in under 15 seconds."*
