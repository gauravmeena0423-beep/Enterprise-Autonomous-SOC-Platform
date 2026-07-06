// ==============================================================================
// ENTERPRISE SOC & DFIR PLATFORM — PHISHING & EMAIL SECURITY JS MODULE
// ==============================================================================
async function loadEmailSecurity() {
    try {
        const res = await APIClient.get("/api/email/inbox");
        if (res && res.emails) {
            document.getElementById("eml-count").textContent = res.emails.length;
            const phish = res.emails.filter(e => e.verdict.includes("PHISHING") || e.verdict.includes("MALICIOUS")).length;
            document.getElementById("eml-phish-count").textContent = phish;
            
            const list = document.getElementById("eml-list");
            if (list) {
                list.innerHTML = "";
                res.emails.forEach(e => {
                    const color = e.risk_score > 70 ? "#ff0055" : (e.risk_score > 40 ? "#ff8c00" : "#00e87a");
                    list.innerHTML += `
                        <div style="padding:12px; background:#0b111e; border-left:4px solid ${color}; border-radius:4px;">
                            <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
                                <span style="font-weight:bold; color:#fff;">${e.subject}</span>
                                <span style="font-size:0.75rem; color:#94a3b8;">${e.timestamp}</span>
                            </div>
                            <div style="font-size:0.8rem; color:#00f0ff; font-family:Consolas;">From: ${e.sender} → To: ${e.recipient}</div>
                            <div style="font-size:0.75rem; color:#cbd5e1; margin:6px 0;">Defanged URL/Payload: <code style="color:#ff8c00;">${e.defanged_url}</code></div>
                            <div style="display:flex; justify-content:space-between; align-items:center; font-size:0.75rem;">
                                <span style="color:${color}; font-weight:bold;">${e.verdict} (${e.risk_score}% Risk)</span>
                                <span style="color:#94a3b8;">SPF: ${e.spf_status} | DKIM: ${e.dkim_status}</span>
                            </div>
                        </div>
                    `;
                });
            }
        }
    } catch (err) { console.error(err); }
}

async function loadPhishingCampaigns() {
    try {
        const res = await APIClient.get("/api/phishing/campaigns");
        if (res && res.campaigns) {
            document.getElementById("camp-count").textContent = res.campaigns.length;
            const list = document.getElementById("camp-list");
            if (list) {
                list.innerHTML = "";
                res.campaigns.forEach(c => {
                    list.innerHTML += `
                        <div style="padding:12px; background:#0b111e; border:1px solid #1e293b; border-radius:4px;">
                            <div style="display:flex; justify-content:space-between; font-weight:bold; color:#fff; margin-bottom:6px;">
                                <span>${c.name}</span>
                                <span style="color:#ff8c00;">${c.status}</span>
                            </div>
                            <div style="font-size:0.8rem; color:#94a3b8; margin-bottom:8px;">Target: ${c.target_department} | Template: ${c.template}</div>
                            <div style="display:grid; grid-template-columns: repeat(4, 1fr); gap:10px; font-size:0.75rem; background:rgba(0,0,0,0.3); padding:8px; border-radius:3px;">
                                <div>Sent: <b style="color:#00f0ff;">${c.sent}</b></div>
                                <div>Opened: <b style="color:#fff;">${c.opened}</b></div>
                                <div>Clicked: <b style="color:#ff0055;">${c.clicked_link} (${c.click_rate})</b></div>
                                <div>Reported to SOC: <b style="color:#00e87a;">${c.reported_to_soc} (${c.report_rate})</b></div>
                            </div>
                        </div>
                    `;
                });
            }
        }
    } catch (err) { console.error(err); }
}

async function launchPhishingSimulation() {
    const name = prompt("Enter Phishing Campaign Name:", "Q4 Executive Spear-Phishing Drill");
    if (!name) return;
    try {
        const res = await APIClient.post("/api/phishing/launch", { name: name, department: "Executive Leadership" });
        if (res && res.status === "SUCCESS") {
            alert("🚀 Campaign Launched Successfully!");
            loadPhishingCampaigns();
        }
    } catch (err) { alert(err.message); }
}
