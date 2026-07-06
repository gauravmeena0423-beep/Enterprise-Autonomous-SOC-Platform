// ==============================================================================
// ENTERPRISE SOC & DFIR PLATFORM — CRYPTOGRAPHY & DEVSECOPS JS MODULE
// ==============================================================================
async function loadCryptoSecurity() {
    try {
        const res = await APIClient.get("/api/crypto/certificates");
        if (res && res.certificates) {
            document.getElementById("cry-count").textContent = res.certificates.length;
            const exp = res.certificates.filter(c => c.status.includes("EXPIR") || c.status.includes("CRITICAL")).length;
            document.getElementById("cry-exp-count").textContent = exp;
            
            const list = document.getElementById("cry-list");
            if (list) {
                list.innerHTML = "";
                res.certificates.forEach(c => {
                    const color = c.status.includes("EXPIRED") || c.status.includes("CRITICAL") ? "#ff0055" : (c.status.includes("WARNING") ? "#ff8c00" : "#00e87a");
                    list.innerHTML += `
                        <div style="padding:12px; background:#0b111e; border-left:4px solid ${color}; border-radius:4px;">
                            <div style="display:flex; justify-content:space-between; font-weight:bold; color:#fff; margin-bottom:4px;">
                                <span style="font-family:Consolas;">🌐 ${c.domain}</span>
                                <span style="color:${color}; font-size:0.75rem;">${c.status}</span>
                            </div>
                            <div style="font-size:0.75rem; color:#94a3b8;">Issuer: ${c.issuer} | Valid Until: <b style="color:#fff;">${c.valid_until}</b></div>
                            <div style="margin-top:6px; font-size:0.75rem; color:#00f0ff;">Algorithm: ${c.key_algorithm} • Protocol: ${c.tls_version}</div>
                        </div>
                    `;
                });
            }
        }
    } catch (err) { console.error(err); }
}

async function loadDevSecOpsPipelines() {
    try {
        const res = await APIClient.get("/api/devsecops/pipelines");
        if (res && res.pipelines) {
            document.getElementById("pipe-count").textContent = res.pipelines.length;
            const blocked = res.pipelines.filter(p => p.build_verdict.includes("BLOCKED") || p.build_verdict.includes("FAIL")).length;
            document.getElementById("pipe-blocked-count").textContent = blocked;
            
            const list = document.getElementById("pipe-list");
            if (list) {
                list.innerHTML = "";
                res.pipelines.forEach(p => {
                    const color = p.build_verdict.includes("BLOCKED") ? "#ff0055" : (p.build_verdict.includes("WARNING") ? "#ff8c00" : "#00e87a");
                    list.innerHTML += `
                        <div style="padding:12px; background:#0b111e; border:1px solid #1e293b; border-radius:4px; border-left:4px solid ${color};">
                            <div style="display:flex; justify-content:space-between; font-weight:bold; color:#fff; margin-bottom:4px;">
                                <span style="font-family:Consolas;">📦 ${p.repository}</span>
                                <span style="color:${color}; font-size:0.75rem;">${p.build_verdict}</span>
                            </div>
                            <div style="font-size:0.75rem; color:#94a3b8; margin-bottom:8px;">Branch: ${p.branch} | Commit: ${p.commit} | Time: ${p.timestamp}</div>
                            <div style="display:grid; grid-template-columns: repeat(4, 1fr); gap:8px; font-size:0.75rem; background:rgba(0,0,0,0.3); padding:8px; border-radius:3px;">
                                <div>SAST Bugs: <b style="color:#ff8c00;">${p.sast_vulnerabilities}</b></div>
                                <div>Secrets Leaked: <b style="color:#ff0055;">${p.secret_leaks_found}</b></div>
                                <div>Dependency CVEs: <b style="color:#ff8c00;">${p.dependency_cves}</b></div>
                                <div>Docker Scan: <b style="color:#00f0ff;">${p.docker_scan_status.split(" ")[0]}</b></div>
                            </div>
                        </div>
                    `;
                });
            }
        }
    } catch (err) { console.error(err); }
}

async function runPipelineScan() {
    try {
        const res = await APIClient.post("/api/devsecops/scan", { repository: "github.com/company/payment-engine" });
        if (res && res.status === "SUCCESS") {
            alert("⚡ Pipeline SAST/SCA Scan Executed Successfully!");
            loadDevSecOpsPipelines();
        }
    } catch (err) { alert(err.message); }
}
