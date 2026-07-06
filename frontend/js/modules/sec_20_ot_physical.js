// ==============================================================================
// ENTERPRISE SOC & DFIR PLATFORM — OT / IOT & PHYSICAL SECURITY JS MODULE
// ==============================================================================
async function loadOTSecurity() {
    try {
        const res = await APIClient.get("/api/iot/devices");
        if (res && res.devices) {
            document.getElementById("iot-count").textContent = res.devices.length;
            const vulns = res.devices.filter(d => d.vulnerability_status.includes("CRITICAL") || d.vulnerability_status.includes("HIGH")).length;
            document.getElementById("iot-vuln-count").textContent = vulns;
            
            const list = document.getElementById("iot-list");
            if (list) {
                list.innerHTML = "";
                res.devices.forEach(d => {
                    const color = d.vulnerability_status.includes("CRITICAL") ? "#ff0055" : (d.vulnerability_status.includes("HIGH") ? "#ff8c00" : "#00e87a");
                    list.innerHTML += `
                        <div style="padding:12px; background:#0b111e; border-left:4px solid ${color}; border-radius:4px;">
                            <div style="display:flex; justify-content:space-between; font-weight:bold; color:#fff; margin-bottom:4px;">
                                <span>${d.device_name} (${d.ip_address})</span>
                                <span style="font-size:0.75rem; color:#00f0ff;">${d.protocol}</span>
                            </div>
                            <div style="font-size:0.75rem; color:#94a3b8; font-family:Consolas;">MAC: ${d.mac_address} | Firmware: ${d.firmware_version}</div>
                            <div style="margin-top:6px; font-size:0.8rem; color:${color}; font-weight:bold;">⚠️ Status: ${d.vulnerability_status}</div>
                        </div>
                    `;
                });
            }
        }
    } catch (err) { console.error(err); }
}

async function loadPhysicalEnvironment() {
    try {
        const res = await APIClient.get("/api/physical/telemetry");
        if (res && res.telemetry) {
            const t = res.telemetry;
            document.getElementById("phys-battery").textContent = t.battery_health;
            document.getElementById("phys-ac").textContent = t.ac_power_status.split(" ")[0];
            document.getElementById("phys-temp").textContent = t.cpu_thermal_temp;
            
            const list = document.getElementById("phys-events-list");
            if (list && t.recent_events) {
                list.innerHTML = "";
                t.recent_events.forEach(e => {
                    const color = e.type === "CRITICAL" ? "#ff0055" : (e.type === "WARNING" ? "#ff8c00" : "#00e87a");
                    list.innerHTML += `
                        <div style="padding:10px; background:#0b111e; border-left:3px solid ${color}; border-radius:3px; display:flex; justify-content:space-between; align-items:center;">
                            <div>
                                <div style="font-weight:bold; color:#fff; font-size:0.85rem;">${e.event}</div>
                                <div style="font-size:0.75rem; color:#64748b;">${e.time}</div>
                            </div>
                            <span style="font-size:0.7rem; padding:2px 6px; border-radius:3px; background:${color}; color:#000; font-weight:bold;">${e.status}</span>
                        </div>
                    `;
                });
            }
        }
    } catch (err) { console.error(err); }
}

async function simulatePowerEvent() {
    try {
        const res = await APIClient.post("/api/physical/simulate-power", {});
        if (res && res.status === "SUCCESS") {
            alert("🚨 POWER SIMULATION: AC Grid Disconnected! UPS Switched to Battery Backup!");
            loadPhysicalEnvironment();
        }
    } catch (err) { alert(err.message); }
}
