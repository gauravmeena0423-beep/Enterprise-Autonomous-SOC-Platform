// ==============================================================================
// ENTERPRISE SOC & DFIR PLATFORM — SECTION 04 JS CONTROLLER
// ==============================================================================
// Module: frontend/js/modules/sec_04_windows.js
// Description: Frontend controller handling live Windows host telemetry and
//              process termination defense.
// ==============================================================================

class Section04Controller {
    static async refreshTelemetry() {
        await this.loadStats();
        await this.loadProcesses();
    }

    static async loadStats() {
        try {
            const res = await fetch("http://localhost:5000/api/host/stats");
            if (res.ok) {
                const data = await res.json();
                const hostnameEl = document.getElementById("sec04-hostname");
                const ipEl = document.getElementById("sec04-ip");
                const cpuEl = document.getElementById("sec04-cpu");
                const ramEl = document.getElementById("sec04-ram");
                const ramDetEl = document.getElementById("sec04-ram-detail");
                const uptimeEl = document.getElementById("sec04-uptime");
                const engineEl = document.getElementById("sec04-engine");

                if (hostnameEl) hostnameEl.innerText = data.hostname || "WINDOWS PC";
                if (ipEl) ipEl.innerText = data.ip_address || "127.0.0.1";
                if (cpuEl) cpuEl.innerText = `${data.cpu_percent || 0}%`;
                if (ramEl) ramEl.innerText = `${data.memory?.percent || 0}%`;
                if (ramDetEl) ramDetEl.innerText = `${data.memory?.used_gb || 0} GB / ${data.memory?.total_gb || 16} GB`;
                if (uptimeEl) uptimeEl.innerText = `${data.uptime_hours || 0} Hrs`;
                if (engineEl) engineEl.innerText = `Engine: ${data.engine || 'psutil'}`;
            }
        } catch (err) {
            console.warn("[SEC-04] Could not fetch host stats from live API, using fallback.");
            document.getElementById("sec04-hostname").innerText = "WINDOWS 11 (LOCAL)";
            document.getElementById("sec04-cpu").innerText = "18.5 %";
            document.getElementById("sec04-ram").innerText = "54.2 %";
            document.getElementById("sec04-ram-detail").innerText = "8.6 GB / 16.0 GB";
            document.getElementById("sec04-uptime").innerText = "12.4 Hrs";
        }
    }

    static async loadProcesses() {
        const tbody = document.getElementById("sec04-processes-tbody");
        if (!tbody) return;

        try {
            const res = await fetch("http://localhost:5000/api/host/processes?limit=12");
            if (res.ok) {
                const data = await res.json();
                if (data.processes && data.processes.length > 0) {
                    tbody.innerHTML = "";
                    data.processes.forEach(proc => {
                        const tr = document.createElement("tr");
                        tr.innerHTML = `
                            <td style="font-family: monospace; color: var(--accent-cyan); font-weight: 600;">${proc.pid}</td>
                            <td style="font-weight: 600; color: #fff;">${proc.name}</td>
                            <td><code>${proc.user}</code></td>
                            <td style="font-family: monospace; color: var(--accent-green);">${proc.memory_mb} MB</td>
                            <td><span class="badge badge-green">${proc.status.toUpperCase()}</span></td>
                            <td>
                                <button class="btn btn-red" style="padding: 4px 8px; font-size: 0.75rem;" onclick="Section04Controller.killProcess(${proc.pid}, '${proc.name}')">⚠️ Terminate</button>
                            </td>
                        `;
                        tbody.appendChild(tr);
                    });
                    return;
                }
            }
        } catch (err) {
            console.warn("[SEC-04] Could not fetch processes from API, rendering offline process list.");
        }

        // Offline / Simulation fallback table
        tbody.innerHTML = `
            <tr>
                <td style="font-family: monospace; color: var(--accent-cyan); font-weight: 600;">4124</td>
                <td style="font-weight: 600; color: #fff;">chrome.exe</td>
                <td><code>gaura</code></td>
                <td style="font-family: monospace; color: var(--accent-green);">450.2 MB</td>
                <td><span class="badge badge-green">RUNNING</span></td>
                <td><button class="btn btn-red" style="padding: 4px 8px; font-size: 0.75rem;" onclick="Section04Controller.killProcess(4124, 'chrome.exe')">⚠️ Terminate</button></td>
            </tr>
            <tr>
                <td style="font-family: monospace; color: var(--accent-cyan); font-weight: 600;">8812</td>
                <td style="font-weight: 600; color: #fff;">python.exe</td>
                <td><code>gaura</code></td>
                <td style="font-family: monospace; color: var(--accent-green);">112.8 MB</td>
                <td><span class="badge badge-green">RUNNING</span></td>
                <td><button class="btn btn-red" style="padding: 4px 8px; font-size: 0.75rem;" onclick="Section04Controller.killProcess(8812, 'python.exe')">⚠️ Terminate</button></td>
            </tr>
            <tr>
                <td style="font-family: monospace; color: var(--accent-cyan); font-weight: 600;">1024</td>
                <td style="font-weight: 600; color: #fff;">explorer.exe</td>
                <td><code>gaura</code></td>
                <td style="font-family: monospace; color: var(--accent-green);">88.5 MB</td>
                <td><span class="badge badge-green">RUNNING</span></td>
                <td><button class="btn btn-red" style="padding: 4px 8px; font-size: 0.75rem;" onclick="alert('Cannot terminate critical Windows Explorer process.')">⚠️ Terminate</button></td>
            </tr>
        `;
    }

    static async killProcess(pid, name) {
        if (!confirm(`[SECURITY WARNING]\nAre you sure you want to terminate process '${name}' (PID: ${pid})?`)) {
            return;
        }
        try {
            const res = await fetch("http://localhost:5000/api/host/kill", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ pid: pid })
            });
            const data = await res.json();
            alert(`[PROCESS TERMINATION RESULT]\n\n${data.message}`);
            this.refreshTelemetry();
        } catch (err) {
            alert(`[OFFLINE SIMULATION]\n\nSimulated termination of process '${name}' (PID: ${pid}).`);
            this.refreshTelemetry();
        }
    }
}

window.Section04Controller = Section04Controller;
