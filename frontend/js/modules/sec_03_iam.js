// ==============================================================================
// ENTERPRISE SOC & DFIR PLATFORM — SECTION 03 JS CONTROLLER
// ==============================================================================
// Module: frontend/js/modules/sec_03_iam.js
// Description: Frontend controller handling Windows login session audits and
//              authentication event logs.
// ==============================================================================

class Section03Controller {
    static async loadIAM() {
        await this.loadSessions();
        await this.loadAudit();
    }

    static async loadSessions() {
        const tbody = document.getElementById("sec03-sessions-tbody");
        if (!tbody) return;

        try {
            const res = await fetch("http://localhost:5000/api/iam/sessions");
            if (res.ok) {
                const data = await res.json();
                if (data.sessions && data.sessions.length > 0) {
                    tbody.innerHTML = "";
                    data.sessions.forEach(sess => {
                        const tr = document.createElement("tr");
                        tr.innerHTML = `
                            <td style="font-weight: 700; color: #fff;">👤 ${sess.username}</td>
                            <td><code>${sess.terminal}</code></td>
                            <td style="font-family: monospace; color: var(--accent-cyan);">${sess.host}</td>
                            <td style="font-family: monospace;">${sess.started}</td>
                            <td><span class="badge badge-purple">${sess.role}</span></td>
                            <td><span class="badge badge-green">${sess.status}</span></td>
                        `;
                        tbody.appendChild(tr);
                    });
                    if (document.getElementById("sec03-active-user")) {
                        document.getElementById("sec03-active-user").innerText = data.sessions[0].username;
                    }
                    return;
                }
            }
        } catch (err) {
            console.warn("[SEC-03] Could not fetch sessions from API, rendering offline fallback.");
        }

        // Offline fallback
        tbody.innerHTML = `
            <tr>
                <td style="font-weight: 700; color: #fff;">👤 gaura</td>
                <td><code>Console (Local Win11)</code></td>
                <td style="font-family: monospace; color: var(--accent-cyan);">WINDOWS-PC</td>
                <td style="font-family: monospace;">2026-07-06 00:15:22</td>
                <td><span class="badge badge-purple">Administrator / Owner</span></td>
                <td><span class="badge badge-green">ACTIVE_LOGGED_IN</span></td>
            </tr>
        `;
    }

    static async loadAudit() {
        const tbody = document.getElementById("sec03-audit-tbody");
        if (!tbody) return;

        try {
            const res = await fetch("http://localhost:5000/api/iam/audit");
            if (res.ok) {
                const data = await res.json();
                if (data.audit_logs && data.audit_logs.length > 0) {
                    tbody.innerHTML = "";
                    let failCount = 0;
                    data.audit_logs.forEach(log => {
                        if (log.status.includes("FAILED")) failCount++;
                        const isFail = log.status.includes("FAILED");
                        const tr = document.createElement("tr");
                        tr.innerHTML = `
                            <td style="font-family: monospace; font-weight: 700; color: ${isFail ? 'var(--accent-red)' : 'var(--accent-green)'};">EVT-${log.event_id}</td>
                            <td style="font-family: monospace;">${log.timestamp}</td>
                            <td style="font-weight: 600; color: #fff;">${log.account}</td>
                            <td>${log.logon_type}</td>
                            <td style="font-family: monospace; color: ${isFail ? 'var(--accent-red)' : 'var(--text-muted)'};">${log.source_ip}</td>
                            <td><span class="badge ${isFail ? 'badge-red' : 'badge-green'}">${log.status}</span></td>
                            <td><span class="badge ${log.risk_level === 'CRITICAL' || log.risk_level === 'HIGH' ? 'badge-red' : 'badge-cyan'}">${log.risk_level}</span></td>
                        `;
                        tbody.appendChild(tr);
                    });
                    if (document.getElementById("sec03-fail-count")) {
                        document.getElementById("sec03-fail-count").innerText = `${failCount} Attempts`;
                    }
                    return;
                }
            }
        } catch (err) {
            console.warn("[SEC-03] Could not fetch audit trail from API, rendering offline fallback.");
        }

        // Offline fallback
        tbody.innerHTML = `
            <tr>
                <td style="font-family: monospace; font-weight: 700; color: var(--accent-green);">EVT-4624</td>
                <td style="font-family: monospace;">2026-07-06 00:45:10</td>
                <td style="font-weight: 600; color: #fff;">gaura</td>
                <td>Interactive (Desktop)</td>
                <td style="font-family: monospace; color: var(--text-muted);">127.0.0.1</td>
                <td><span class="badge badge-green">SUCCESS</span></td>
                <td><span class="badge badge-cyan">LOW</span></td>
            </tr>
            <tr>
                <td style="font-family: monospace; font-weight: 700; color: var(--accent-red);">EVT-4625</td>
                <td style="font-family: monospace;">2026-07-06 00:30:15</td>
                <td style="font-weight: 600; color: #fff;">admin</td>
                <td>Network (SMB / RDP)</td>
                <td style="font-family: monospace; color: var(--accent-red);">185.220.101.45</td>
                <td><span class="badge badge-red">FAILED_BAD_PASSWORD</span></td>
                <td><span class="badge badge-red">CRITICAL</span></td>
            </tr>
            <tr>
                <td style="font-family: monospace; font-weight: 700; color: var(--accent-red);">EVT-4625</td>
                <td style="font-family: monospace;">2026-07-06 00:15:00</td>
                <td style="font-weight: 600; color: #fff;">root</td>
                <td>SSH Socket (VM-03)</td>
                <td style="font-family: monospace; color: var(--accent-red);">141.98.11.23</td>
                <td><span class="badge badge-red">FAILED_BAD_PASSWORD</span></td>
                <td><span class="badge badge-red">HIGH</span></td>
            </tr>
        `;
    }
}

window.Section03Controller = Section03Controller;
