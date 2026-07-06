// ==============================================================================
// ENTERPRISE SOC & DFIR PLATFORM — REST API CLIENT (`api_client.js`)
// ==============================================================================
// Connects the frontend UI to the Python Flask backend server running on port 5000.
// Includes automatic error handling and fallback simulation if backend is offline.
// ==============================================================================

const API_BASE_URL = 'http://localhost:5000/api';

class SOCAPIClient {
  static async checkHealth() {
    try {
      const res = await fetch(`${API_BASE_URL}/health`, { method: 'GET' });
      if (!res.ok) throw new Error('API server returned error');
      return await res.json();
    } catch (e) {
      console.warn("⚠️ Python API Offline. Using local demo fallback.", e);
      return { status: "OFFLINE", version: "DEMO-MODE" };
    }
  }

  static async getStats() {
    try {
      const res = await fetch(`${API_BASE_URL}/stats`);
      if (!res.ok) throw new Error();
      return await res.json();
    } catch (e) {
      return {
        critical_alerts_24h: 14,
        active_investigations: 3,
        soar_auto_contained: 128,
        edr_coverage_percent: 100,
        top_attackers: [
          {"ip": "185.220.101.45", "country": "RU", "attacks": 1420, "type": "SSH Brute Force", "status": "BLOCKED"},
          {"ip": "103.145.12.88", "country": "CN", "attacks": 890, "type": "Webshell Drop", "status": "BLOCKED"},
          {"ip": "45.133.1.20", "country": "IR", "attacks": 650, "type": "SQL Injection", "status": "BLOCKED"}
        ]
      };
    }
  }

  static async enrichIP(ip) {
    try {
      const res = await fetch(`${API_BASE_URL}/enrich?ip=${encodeURIComponent(ip)}`);
      if (!res.ok) throw new Error();
      return await res.json();
    } catch (e) {
      return {
        ip: ip,
        status: "success",
        risk_score: 88,
        verdict: "CRITICAL THREAT (DEMO FALLBACK)",
        geo: {"country": "Russian Federation", "city": "Moscow", "isp": "Rostelecom PJSC"},
        sources: {
          "virustotal": {"detection_ratio": "54/89", "status": "Malicious"},
          "abuseipdb": {"abuse_confidence_score": "98%", "total_reports": 314}
        },
        is_real_api: false
      };
    }
  }

  static async executeSOAR(ip, caseId) {
    try {
      const res = await fetch(`${API_BASE_URL}/soar/contain`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ip, case_id: caseId })
      });
      if (!res.ok) throw new Error();
      return await res.json();
    } catch (e) {
      return {
        timestamp: new Date().toLocaleTimeString(),
        case_id: caseId,
        target_ip: ip,
        playbook: "PB-03 Sub-15s Containment",
        status: "SUCCESS (DEMO)",
        mttr_seconds: 1.42,
        steps_executed: [
          {"step": "1. Firewall Block Rule Injection", "result": "BLOCKED — Rule ID #10004"},
          {"step": "2. Endpoint EDR Quarantine", "result": "QUARANTINED — Network sockets closed"},
          {"step": "3. Case Management Audit Update", "result": "UPDATED — Status set to CONTAINED"}
        ]
      };
    }
  }

  static async getSOARLogs() {
    try {
      const res = await fetch(`${API_BASE_URL}/soar/logs`);
      if (!res.ok) throw new Error();
      const data = await res.json();
      return data.logs || [];
    } catch (e) {
      return [];
    }
  }
}
