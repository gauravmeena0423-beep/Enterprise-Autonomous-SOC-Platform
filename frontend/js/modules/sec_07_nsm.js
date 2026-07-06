// ==============================================================================
// ENTERPRISE SOC & DFIR PLATFORM — SECTION 07 JS CONTROLLER
// ==============================================================================
// Module: frontend/js/modules/sec_07_nsm.js
// Description: Frontend controller handling real-time network socket
//              surveillance and foreign IP enrichment redirection.
// ==============================================================================

class Section07Controller {
    static async loadConnections() {
        const tbody = document.getElementById("sec07-connections-tbody");
        if (!tbody) return;

        try {
            const res = await fetch("http://localhost:5000/api/host/connections?limit=15");
            if (res.ok) {
                const data = await res.json();
                if (data.connections && data.connections.length > 0) {
                    tbody.innerHTML = "";
                    let listenCount = 0;
                    let estCount = 0;
                    
                    data.connections.forEach(conn => {
                        if (conn.status === "LISTENING") listenCount++;
                        if (conn.status === "ESTABLISHED") estCount++;

                        const isRemote = conn.remote_address && conn.remote_address !== "*" && !conn.remote_address.startsWith("127.") && !conn.remote_address.startsWith("0.0.0.0");
                        const remoteIp = isRemote ? conn.remote_address.split(":")[0] : null;

                        const tr = document.createElement("tr");
                        tr.innerHTML = `
                            <td style="font-weight: 600; color: var(--accent-purple);">${conn.protocol}</td>
                            <td style="font-family: monospace; color: #fff;">${conn.local_address}</td>
                            <td style="font-family: monospace; color: ${isRemote ? 'var(--accent-red)' : 'var(--text-muted)'};">${conn.remote_address}</td>
                            <td><span class="badge ${conn.status === 'LISTENING' ? 'badge-green' : 'badge-cyan'}">${conn.status}</span></td>
                            <td style="font-family: monospace;">${conn.pid}</td>
                            <td>
                                ${remoteIp ? `
                                    <button class="btn btn-cyan" style="padding: 4px 8px; font-size: 0.75rem;" onclick="switchTab('16'); Section16Controller.enrichIP('${remoteIp}')">🔍 Enrich (§16)</button>
                                    <button class="btn btn-red" style="padding: 4px 8px; font-size: 0.75rem;" onclick="switchTab('12'); Section12Controller.prefillIP('${remoteIp}')">🚨 Ban (§12)</button>
                                ` : `<span style="color: var(--text-muted); font-size: 0.75rem;">Local Socket</span>`}
                            </td>
                        `;
                        tbody.appendChild(tr);
                    });

                    const lEl = document.getElementById("sec07-listen-count");
                    const eEl = document.getElementById("sec07-est-count");
                    if (lEl) lEl.innerText = `${listenCount} Sockets`;
                    if (eEl) eEl.innerText = `${estCount} Sessions`;
                    return;
                }
            }
        } catch (err) {
            console.warn("[SEC-07] Could not fetch connections from API, rendering offline socket radar.");
        }

        // Offline / Simulation fallback table
        tbody.innerHTML = `
            <tr>
                <td style="font-weight: 600; color: var(--accent-purple);">TCP</td>
                <td style="font-family: monospace; color: #fff;">127.0.0.1:5000</td>
                <td style="font-family: monospace; color: var(--text-muted);">0.0.0.0:0</td>
                <td><span class="badge badge-green">LISTENING</span></td>
                <td style="font-family: monospace;">8812</td>
                <td><span style="color: var(--text-muted); font-size: 0.75rem;">Local Flask API</span></td>
            </tr>
            <tr>
                <td style="font-weight: 600; color: var(--accent-purple);">TCP</td>
                <td style="font-family: monospace; color: #fff;">192.168.56.1:52104</td>
                <td style="font-family: monospace; color: var(--accent-red);">185.220.101.45:443</td>
                <td><span class="badge badge-cyan">ESTABLISHED</span></td>
                <td style="font-family: monospace;">4124</td>
                <td>
                    <button class="btn btn-cyan" style="padding: 4px 8px; font-size: 0.75rem;" onclick="switchTab('16'); Section16Controller.enrichIP('185.220.101.45')">🔍 Enrich (§16)</button>
                    <button class="btn btn-red" style="padding: 4px 8px; font-size: 0.75rem;" onclick="switchTab('12'); Section12Controller.prefillIP('185.220.101.45')">🚨 Ban (§12)</button>
                </td>
            </tr>
            <tr>
                <td style="font-weight: 600; color: var(--accent-purple);">TCP</td>
                <td style="font-family: monospace; color: #fff;">192.168.56.1:52110</td>
                <td style="font-family: monospace; color: var(--accent-red);">141.98.11.23:80</td>
                <td><span class="badge badge-cyan">ESTABLISHED</span></td>
                <td style="font-family: monospace;">4124</td>
                <td>
                    <button class="btn btn-cyan" style="padding: 4px 8px; font-size: 0.75rem;" onclick="switchTab('16'); Section16Controller.enrichIP('141.98.11.23')">🔍 Enrich (§16)</button>
                    <button class="btn btn-red" style="padding: 4px 8px; font-size: 0.75rem;" onclick="switchTab('12'); Section12Controller.prefillIP('141.98.11.23')">🚨 Ban (§12)</button>
                </td>
            </tr>
            <tr>
                <td style="font-weight: 600; color: var(--accent-purple);">UDP</td>
                <td style="font-family: monospace; color: #fff;">0.0.0.0:5353</td>
                <td style="font-family: monospace; color: var(--text-muted);">*:*</td>
                <td><span class="badge badge-green">LISTENING</span></td>
                <td style="font-family: monospace;">1120</td>
                <td><span style="color: var(--text-muted); font-size: 0.75rem;">Local Socket</span></td>
            </tr>
        `;
    }
}

window.Section07Controller = Section07Controller;
