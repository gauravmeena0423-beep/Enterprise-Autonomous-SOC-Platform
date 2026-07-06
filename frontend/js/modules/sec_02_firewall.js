// ==============================================================================
// ENTERPRISE SOC & DFIR PLATFORM — PERIMETER FIREWALL & CLOUD JS MODULE
// ==============================================================================
// Module: frontend/js/modules/sec_02_firewall.js
// Description: Frontend controller for Section 02 (Perimeter Defense) and
//              Section 05 (Cloud Architecture & Zero-Trust Gateways).
// ==============================================================================

async function loadPerimeterFirewallData() {
    console.log("[*] Fetching Section 02 Perimeter Firewall & Routing data...");
    try {
        // Fetch Firewall Status
        const statusRes = await APIClient.get("/api/firewall/status");
        if (statusRes && statusRes.status === "OPTIMAL") {
            const totElem = document.getElementById("fw-total-rules");
            const actElem = document.getElementById("fw-active-rules");
            const blkElem = document.getElementById("fw-blocked-packets");
            const modeElem = document.getElementById("fw-inspection-mode");
            const polElem = document.getElementById("fw-default-policy");
            
            if (totElem) totElem.textContent = statusRes.total_acl_rules;
            if (actElem) actElem.textContent = statusRes.active_acl_rules;
            if (blkElem) blkElem.textContent = statusRes.packets_blocked_24h.toLocaleString();
            if (modeElem) modeElem.textContent = statusRes.inspection_mode;
            if (polElem) polElem.textContent = statusRes.default_policy;
        }

        // Fetch ACL Rules
        const rulesRes = await APIClient.get("/api/firewall/rules");
        if (rulesRes && rulesRes.rules) {
            renderAclRulesTable(rulesRes.rules);
        }

        // Fetch Routing Table
        const routeRes = await APIClient.get("/api/firewall/routing");
        if (routeRes && routeRes.routes) {
            renderRoutingTable(routeRes.routes);
        }

    } catch (err) {
        console.error("[-] Error loading Perimeter Firewall data:", err);
    }
}

function renderAclRulesTable(rules) {
    const tbody = document.getElementById("acl-rules-tbody");
    if (!tbody) return;
    
    tbody.innerHTML = "";
    if (rules.length === 0) {
        tbody.innerHTML = '<tr><td colspan="8" style="text-align: center; padding: 20px; color: #64748b;">No ACL rules configured.</td></tr>';
        return;
    }

    rules.forEach(r => {
        const tr = document.createElement("tr");
        tr.style.borderBottom = "1px solid #1e293b";
        tr.style.opacity = r.enabled ? "1" : "0.5";
        
        const actionBadge = r.action === "ALLOW" ? 
            '<span class="badge badge-success" style="font-size:0.75rem;">✅ ALLOW</span>' : 
            '<span class="badge badge-danger" style="font-size:0.75rem;">🚫 DENY</span>';
            
        const protoColor = r.protocol === "TCP" ? "#00f0ff" : (r.protocol === "UDP" ? "#ffcc00" : "#ff0055");
        
        tr.innerHTML = `
            <td style="padding: 10px; font-family: Consolas; font-weight: bold; color: #fff;">${r.id}<br><span style="font-size: 0.75rem; color: #64748b;">PRI: ${r.priority}</span></td>
            <td style="padding: 10px;">${actionBadge}</td>
            <td style="padding: 10px; font-family: Consolas; color: ${protoColor}; font-weight: bold;">${r.protocol}</td>
            <td style="padding: 10px; font-family: Consolas; color: #e2e8f0;">${r.source}</td>
            <td style="padding: 10px; font-family: Consolas; color: #00e87a;">${r.dest_port}</td>
            <td style="padding: 10px; color: #cbd5e1;">${r.description}</td>
            <td style="padding: 10px; font-family: Consolas; color: #ff8c00;">${r.hits.toLocaleString()}</td>
            <td style="padding: 10px;">
                <button class="btn btn-sm ${r.enabled ? 'btn-outline' : 'btn-primary'}" 
                        style="padding: 4px 8px; font-size: 0.75rem; border-color: ${r.enabled ? '#00e87a' : '#64748b'}; color: ${r.enabled ? '#00e87a' : '#fff'};"
                        onclick="toggleAclRuleStatus('${r.id}')">
                    ${r.enabled ? '🟢 ENABLED' : '⚫ DISABLED'}
                </button>
            </td>
        `;
        tbody.appendChild(tr);
    });
}

function renderRoutingTable(routes) {
    const tbody = document.getElementById("routing-table-tbody");
    if (!tbody) return;
    
    tbody.innerHTML = "";
    routes.forEach(rt => {
        const tr = document.createElement("tr");
        tr.style.borderBottom = "1px solid #1e293b";
        tr.innerHTML = `
            <td style="padding: 10px; color: #00f0ff; font-weight: bold;">${rt.destination}</td>
            <td style="padding: 10px; color: #e2e8f0;">${rt.gateway}</td>
            <td style="padding: 10px; color: #00e87a;">${rt.interface}</td>
            <td style="padding: 10px; color: #ffcc00;">${rt.metric}</td>
            <td style="padding: 10px; color: #cbd5e1;">${rt.type}</td>
        `;
        tbody.appendChild(tr);
    });
}

async function submitAclRule(event) {
    event.preventDefault();
    const action = document.getElementById("acl-action").value;
    const proto = document.getElementById("acl-proto").value;
    const source = document.getElementById("acl-source").value;
    const port = document.getElementById("acl-port").value;
    const desc = document.getElementById("acl-desc").value;

    console.log(`[*] Adding ACL Rule: ${action} ${proto} from ${source} to port ${port}`);
    try {
        const res = await APIClient.post("/api/firewall/rules", {
            action: action,
            protocol: proto,
            source: source,
            dest_port: port,
            description: desc
        });

        if (res && res.status === "SUCCESS") {
            alert(`🛡️ SUCCESS: Firewall Rule ${res.rule.id} Enforced!`);
            document.getElementById("acl-rule-form").reset();
            loadPerimeterFirewallData();
        }
    } catch (err) {
        alert("[-] Failed to add firewall rule: " + err.message);
    }
}

async function toggleAclRuleStatus(ruleId) {
    console.log(`[*] Toggling ACL Rule status for: ${ruleId}`);
    try {
        const res = await APIClient.post(`/api/firewall/toggle/${ruleId}`, {});
        if (res && res.status === "SUCCESS") {
            loadPerimeterFirewallData();
        }
    } catch (err) {
        alert("[-] Failed to toggle rule status: " + err.message);
    }
}

// ==============================================================================
// SECTION 05: CLOUD GATEWAYS & ZERO-TRUST ARCHITECTURE FUNCTIONS
// ==============================================================================

async function loadCloudSecurityData() {
    console.log("[*] Fetching Section 05 Cloud Gateways data...");
    try {
        const res = await APIClient.get("/api/cloud/status");
        if (res && res.status === "ONLINE") {
            const meshElem = document.getElementById("cloud-mesh-status");
            const nodeElem = document.getElementById("cloud-node-count");
            const tunElem = document.getElementById("cloud-tunnel-count");
            
            if (meshElem) meshElem.textContent = res.status;
            if (nodeElem) nodeElem.textContent = res.cloud_provider_count;
            if (tunElem) tunElem.textContent = res.total_active_tunnels;
            
            renderCloudGateways(res.gateways || []);
        }
    } catch (err) {
        console.error("[-] Error loading Cloud Security data:", err);
    }
}

function renderCloudGateways(gateways) {
    const container = document.getElementById("cloud-gateways-container");
    if (!container) return;
    
    container.innerHTML = "";
    gateways.forEach(gw => {
        const card = document.createElement("div");
        card.className = "card";
        card.style.padding = "20px";
        card.style.background = "#131c2e";
        card.style.border = "1px solid #1e293b";
        card.style.borderRadius = "8px";
        card.style.boxShadow = "0 4px 12px rgba(0,0,0,0.3)";
        
        const isLocal = gw.ip === "127.0.0.1";
        const borderColor = isLocal ? "#00e87a" : "#00f0ff";
        card.style.borderTop = `4px solid ${borderColor}`;

        card.innerHTML = `
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
                <span style="font-size: 0.9rem; font-weight: bold; color: #fff;">${gw.node_id}</span>
                <span class="badge badge-success" style="font-size: 0.75rem;">🟢 ONLINE</span>
            </div>
            
            <div style="font-size: 0.85rem; color: #cbd5e1; margin-bottom: 15px;">
                <div style="margin-bottom: 6px;"><strong>Provider:</strong> <span style="color: ${borderColor};">${gw.provider}</span></div>
                <div style="margin-bottom: 6px;"><strong>Gateway IP:</strong> <span style="font-family: Consolas; color: #fff;">${gw.ip}</span></div>
                <div style="margin-bottom: 6px;"><strong>Edge WAF:</strong> <span style="color: #ff8c00;">${gw.waf_mode}</span></div>
                <div style="margin-bottom: 6px;"><strong>DDoS Mitigation:</strong> <span style="color: #00e87a;">${gw.ddos_mitigation}</span></div>
                <div style="margin-bottom: 6px;"><strong>Active VPN Tunnels:</strong> <span style="color: #ffcc00;">${gw.active_tunnels} Tunnels</span></div>
            </div>
            
            <div style="display: flex; justify-content: space-between; align-items: center; padding-top: 10px; border-top: 1px solid #1e293b; font-size: 0.8rem; color: #64748b;">
                <span>Latency: <strong style="color: #00f0ff;">${gw.latency_ms} ms</strong></span>
                <span>mTLS 1.3 Strict</span>
            </div>
        `;
        container.appendChild(card);
    });
}
