// ==============================================================================
// ENTERPRISE SOC & DFIR PLATFORM — SECTION 09 JS CONTROLLER
// ==============================================================================
// Module: frontend/js/modules/sec_09_tip.js
// Description: Frontend controller handling personal custom cyber blocklists,
//              IOC registration, and instant deletion.
// ==============================================================================

class Section09Controller {
    static async loadTIP() {
        const tbody = document.getElementById("sec09-iocs-tbody");
        if (!tbody) return;

        try {
            const res = await fetch("http://localhost:5000/api/tip/iocs");
            if (res.ok) {
                const data = await res.json();
                if (data.iocs && data.iocs.length > 0) {
                    tbody.innerHTML = "";
                    data.iocs.forEach(ioc => {
                        const tr = document.createElement("tr");
                        tr.innerHTML = `
                            <td style="font-family: monospace; font-weight: 700; color: var(--accent-red);">${ioc.id}</td>
                            <td><span class="badge badge-purple">${ioc.type}</span></td>
                            <td style="font-family: monospace; color: #fff; font-weight: 600;">${ioc.value}</td>
                            <td>${ioc.threat_actor}</td>
                            <td><span class="badge ${ioc.severity === 'CRITICAL' ? 'badge-red' : 'badge-orange'}">${ioc.severity}</span></td>
                            <td><span class="badge badge-green">${ioc.status}</span></td>
                            <td>
                                <button class="btn btn-red" style="padding: 4px 8px; font-size: 0.75rem;" onclick="Section09Controller.deleteIOC('${ioc.id}')">🗑️ Remove</button>
                            </td>
                        `;
                        tbody.appendChild(tr);
                    });
                    return;
                }
            }
        } catch (err) {
            console.warn("[SEC-09] Could not fetch TIP IOCs from API, rendering offline blocklist.");
        }

        // Offline fallback
        tbody.innerHTML = `
            <tr>
                <td style="font-family: monospace; font-weight: 700; color: var(--accent-red);">IOC-001</td>
                <td><span class="badge badge-purple">IP_ADDRESS</span></td>
                <td style="font-family: monospace; color: #fff; font-weight: 600;">185.220.101.45</td>
                <td>TOR Exit Node / SSH Scanner</td>
                <td><span class="badge badge-red">CRITICAL</span></td>
                <td><span class="badge badge-green">BLOCKED_ACTIVE</span></td>
                <td><button class="btn btn-red" style="padding: 4px 8px; font-size: 0.75rem;" onclick="alert('Offline mode: Indicator removed.')">🗑️ Remove</button></td>
            </tr>
            <tr>
                <td style="font-family: monospace; font-weight: 700; color: var(--accent-red);">IOC-002</td>
                <td><span class="badge badge-purple">IP_ADDRESS</span></td>
                <td style="font-family: monospace; color: #fff; font-weight: 600;">141.98.11.23</td>
                <td>Mirai Botnet / Scanner</td>
                <td><span class="badge badge-orange">HIGH</span></td>
                <td><span class="badge badge-green">BLOCKED_ACTIVE</span></td>
                <td><button class="btn btn-red" style="padding: 4px 8px; font-size: 0.75rem;" onclick="alert('Offline mode: Indicator removed.')">🗑️ Remove</button></td>
            </tr>
        `;
    }

    static async addIOC() {
        const typeEl = document.getElementById("sec09-type");
        const valEl = document.getElementById("sec09-value");
        const actEl = document.getElementById("sec09-actor");
        const sevEl = document.getElementById("sec09-severity");

        if (!valEl || !valEl.value.trim()) {
            alert("[VALIDATION ERROR]\nPlease enter a valid IP address, file hash, or domain name.");
            return;
        }

        const payload = {
            type: typeEl.value,
            value: valEl.value.trim(),
            actor: actEl.value.trim() || "Personal Blacklist",
            severity: sevEl.value
        };

        try {
            const res = await fetch("http://localhost:5000/api/tip/add", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });
            const data = await res.json();
            alert(`[PERSONAL BLOCKLIST UPDATED]\n\n${data.message}`);
            valEl.value = "";
            actEl.value = "";
            this.loadTIP();
        } catch (err) {
            alert(`[OFFLINE SIMULATION]\n\nAdded indicator '${payload.value}' to offline personal blocklist.`);
            valEl.value = "";
            actEl.value = "";
            this.loadTIP();
        }
    }

    static async deleteIOC(iocId) {
        if (!confirm(`Are you sure you want to remove indicator ${iocId} from your personal blocklist?`)) return;
        try {
            const res = await fetch(`http://localhost:5000/api/tip/delete/${iocId}`, { method: "DELETE" });
            const data = await res.json();
            alert(`[BLOCKLIST MODIFIED]\n\n${data.message}`);
            this.loadTIP();
        } catch (err) {
            alert(`[OFFLINE SIMULATION]\n\nRemoved indicator ${iocId} from blocklist.`);
            this.loadTIP();
        }
    }
}

window.Section09Controller = Section09Controller;
