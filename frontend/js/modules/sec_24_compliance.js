// ==============================================================================
// ENTERPRISE SOC & DFIR PLATFORM — COMPLIANCE & DLP JS MODULE
// ==============================================================================
// Module: frontend/js/modules/sec_24_compliance.js
// Description: Frontend controller for Section 24 (CIS Compliance Management)
//              and Section 19 (Data Loss Prevention - DLP & Secret Scanner).
// ==============================================================================

async function loadCISComplianceData() {
    console.log("[*] Fetching Section 24 CIS Compliance & Hardening data...");
    try {
        const statusRes = await APIClient.get("/api/compliance/status");
        if (statusRes && statusRes.status === "OPTIMAL") {
            const scoreElem = document.getElementById("cis-score-val");
            const passElem = document.getElementById("cis-passed-val");
            const warnElem = document.getElementById("cis-warning-val");
            const failElem = document.getElementById("cis-failed-val");
            const badgeElem = document.getElementById("cis-grade-badge");

            if (scoreElem) scoreElem.textContent = `${statusRes.overall_score_pct}%`;
            if (passElem) passElem.textContent = statusRes.passed_controls;
            if (warnElem) warnElem.textContent = statusRes.warning_controls;
            if (failElem) failElem.textContent = statusRes.failed_controls;
            if (badgeElem) badgeElem.textContent = statusRes.grade;
        }

        const benchRes = await APIClient.get("/api/compliance/benchmarks");
        if (benchRes && benchRes.benchmarks) {
            renderCISBenchmarksTable(benchRes.benchmarks);
        }
    } catch (err) {
        console.error("[-] Error loading CIS compliance data:", err);
    }
}

function renderCISBenchmarksTable(benchmarks) {
    const tbody = document.getElementById("cis-benchmarks-tbody");
    if (!tbody) return;
    
    tbody.innerHTML = "";
    benchmarks.forEach(b => {
        const tr = document.createElement("tr");
        tr.style.borderBottom = "1px solid #1e293b";
        
        const statusBadge = b.status === "PASS" ? 
            '<span class="badge badge-success" style="font-size:0.75rem;">🟢 PASS</span>' : 
            '<span class="badge badge-warning" style="font-size:0.75rem;">🟡 WARNING</span>';
            
        const sevColor = b.severity === "CRITICAL" ? "#ff0055" : (b.severity === "HIGH" ? "#ff8c00" : "#ffcc00");

        tr.innerHTML = `
            <td style="padding: 10px; font-family: Consolas; font-weight: bold; color: #00f0ff;">${b.id}</td>
            <td style="padding: 10px; color: #fff; font-weight: 500;">${b.title}</td>
            <td style="padding: 10px; color: #cbd5e1;">${b.category}</td>
            <td style="padding: 10px; font-family: Consolas; font-weight: bold; color: ${sevColor};">${b.severity}</td>
            <td style="padding: 10px;">${statusBadge}</td>
            <td style="padding: 10px; font-size: 0.8rem; color: #94a3b8; font-family: Consolas;">${b.remediation}</td>
        `;
        tbody.appendChild(tr);
    });
}

async function runCISComplianceScan() {
    console.log("[*] Executing live OS Hardening Compliance Audit...");
    const btn = document.querySelector("#view-24 button");
    if (btn) {
        btn.disabled = true;
        btn.innerHTML = "⌛ Auditing Windows Registry & GPO...";
    }

    try {
        const res = await APIClient.post("/api/compliance/scan", {});
        if (res && res.status === "SUCCESS") {
            alert(`✅ AUDIT COMPLETE: Windows Hardening Score verified at ${res.summary.overall_score_pct}% (${res.summary.grade})`);
            loadCISComplianceData();
        }
    } catch (err) {
        alert("[-] Failed to execute compliance audit: " + err.message);
    } finally {
        if (btn) {
            btn.disabled = false;
            btn.innerHTML = "⚡ Re-Run Hardening Audit";
        }
    }
}

// ==============================================================================
// SECTION 19: DATA LOSS PREVENTION (DLP) FUNCTIONS
// ==============================================================================

async function loadDLPData() {
    console.log("[*] Fetching Section 19 Data Loss Prevention data...");
    try {
        const statusRes = await APIClient.get("/api/dlp/status");
        if (statusRes && statusRes.status === "ACTIVE") {
            const rulesElem = document.getElementById("dlp-rules-count");
            const leaksElem = document.getElementById("dlp-leaks-count");
            
            if (rulesElem) rulesElem.textContent = statusRes.active_rules_count;
            if (leaksElem) leaksElem.textContent = statusRes.total_leaks_prevented.toLocaleString();
        }

        const rulesRes = await APIClient.get("/api/dlp/rules");
        if (rulesRes && rulesRes.rules) {
            renderDLPRulesTable(rulesRes.rules);
        }
    } catch (err) {
        console.error("[-] Error loading DLP data:", err);
    }
}

function renderDLPRulesTable(rules) {
    const tbody = document.getElementById("dlp-rules-tbody");
    if (!tbody) return;
    
    tbody.innerHTML = "";
    rules.forEach(r => {
        const tr = document.createElement("tr");
        tr.style.borderBottom = "1px solid #1e293b";
        
        const sevColor = r.severity === "CRITICAL" ? "#ff0055" : (r.severity === "HIGH" ? "#ff8c00" : "#ffcc00");
        const actionBadge = r.action.includes("BLOCK") ? 
            `<span class="badge badge-danger" style="font-size:0.7rem;">🚫 ${r.action}</span>` : 
            `<span class="badge badge-warning" style="font-size:0.7rem;">⚠️ ${r.action}</span>`;

        tr.innerHTML = `
            <td style="padding: 10px; font-family: Consolas; font-weight: bold; color: #00f0ff;">${r.id}</td>
            <td style="padding: 10px; color: #fff; font-weight: 500;">${r.name}</td>
            <td style="padding: 10px; font-family: Consolas; font-weight: bold; color: ${sevColor};">${r.severity}</td>
            <td style="padding: 10px;">${actionBadge}</td>
            <td style="padding: 10px; font-family: Consolas; color: #ff8c00; font-weight: bold;">${r.hits} Leaks Blocked</td>
        `;
        tbody.appendChild(tr);
    });
}

function insertDummyLeak(type) {
    const input = document.getElementById("dlp-payload-input");
    if (!input) return;
    
    if (type === "aws") {
        input.value = "import boto3\n# Secret AWS ID for deployment\naws_access_key = 'AKIAIOSFODNN7EXAMPLE'\nclient = boto3.client('s3')";
    } else if (type === "gh") {
        input.value = "git clone https://ghp_a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8@github.com/enterprise/secret-repo.git";
    } else if (type === "cc") {
        input.value = "Customer Order #9921\nName: Gaurav\nPayment PAN: 4532015112830360\nCVV: 891";
    }
}

async function submitDLPScan(event) {
    event.preventDefault();
    const payload = document.getElementById("dlp-payload-input").value;
    const resultsBox = document.getElementById("dlp-scan-results");
    
    console.log("[*] Executing inline DLP scan on submitted payload...");
    try {
        const res = await APIClient.post("/api/dlp/scan", { payload: payload });
        if (!res || !resultsBox) return;
        
        resultsBox.style.display = "block";
        if (res.status === "LEAK_DETECTED") {
            resultsBox.style.border = "1px solid #ff0055";
            resultsBox.style.background = "rgba(255, 0, 85, 0.1)";
            
            let html = `<h4 style="color: #ff0055; margin: 0 0 10px 0;">🚫 ALERT: SENSITIVE DATA EXFILTRATION BLOCKED!</h4>`;
            html += `<p style="font-size: 0.85rem; color: #cbd5e1; margin-bottom: 10px;">Our inline DLP engine intercepted <strong>${res.findings_count} security violation(s)</strong> in your text payload:</p>`;
            html += `<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #fff;">`;
            
            res.findings.forEach(f => {
                html += `<li style="margin-bottom: 6px;"><strong>[${f.rule_id}] ${f.rule_name}</strong> (${f.severity})<br>Action: <span style="color: #ff8c00;">${f.action}</span> | Intercepted Token: <code style="color: #00f0ff; background: #0b111e; padding: 2px 6px; border-radius: 4px;">${f.matched_snippet}</code></li>`;
            });
            
            html += `</ul>`;
            resultsBox.innerHTML = html;
            loadDLPData(); // Refresh leak counter
        } else {
            resultsBox.style.border = "1px solid #00e87a";
            resultsBox.style.background = "rgba(0, 232, 122, 0.1)";
            resultsBox.innerHTML = `
                <h4 style="color: #00e87a; margin: 0 0 6px 0;">✅ CLEAN PAYLOAD: NO SECRETS OR PII DETECTED</h4>
                <p style="font-size: 0.85rem; color: #cbd5e1; margin: 0;">The submitted text passed all regex and entropy inspection rules safely.</p>
            `;
        }
    } catch (err) {
        alert("[-] DLP Scan failed: " + err.message);
    }
}
