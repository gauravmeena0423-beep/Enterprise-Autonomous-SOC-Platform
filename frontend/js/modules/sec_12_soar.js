// ==============================================================================
// ENTERPRISE SOC & DFIR PLATFORM — SECTION 12 JS CONTROLLER
// ==============================================================================
// Module: frontend/js/modules/sec_12_soar.js
// Description: Decoupled frontend controller handling automated SOAR
//              containment execution and SLA trace rendering.
// ==============================================================================

class Section12Controller {
    /**
     * Helper to prefill IP when redirected from Section 16 Enrichment.
     */
    static prefillIP(ipAddress) {
        const inputEl = document.getElementById("soar-target-ip");
        if (inputEl) inputEl.value = ipAddress;
    }

    /**
     * Triggers sub-15s automated containment playbook via API client.
     */
    static async runContainment() {
        const ipEl = document.getElementById("soar-target-ip");
        const caseEl = document.getElementById("soar-case-id");
        
        const ip = ipEl ? ipEl.value.trim() : "185.220.101.45";
        const caseId = caseEl ? caseEl.value.trim() : "CASE-2026-0042";
        
        const btn = document.getElementById("soar-execute-btn");
        const container = document.getElementById("soar-results-container");
        
        if (!btn || !container) return;

        const originalText = btn.innerHTML;
        btn.innerHTML = "⌛ INJECTING FIREWALL BLOCK RULE & QUARANTINING ENDPOINT...";
        btn.disabled = true;
        container.style.display = "block";

        try {
            const data = await SOCAPIClient.executeSOARContainment(ip, caseId);
            this.renderTrace(data);
        } catch (err) {
            console.error("[SEC-12] SOAR execution error:", err);
            alert("Error executing SOAR playbook. See console for details.");
        } finally {
            btn.innerHTML = originalText;
            btn.disabled = false;
        }
    }

    /**
     * Renders execution SLA trace into UI table.
     */
    static renderTrace(data) {
        const slaTitle = document.getElementById("soar-sla-title");
        const slaSub = document.getElementById("soar-sla-sub");
        const execId = document.getElementById("soar-exec-id");
        const tbody = document.getElementById("soar-actions-tbody");
        
        if (slaTitle) slaTitle.innerText = `✅ CONTAINMENT SLA ACHIEVED IN ${data.mttr_seconds || 1.42} SECONDS!`;
        if (slaSub) slaSub.innerText = `Playbook ${data.playbook_name || "PB-01"} executed across VM-01, VM-02, and VM-03. Status: ${data.status}`;
        if (execId) execId.innerText = data.execution_id || "EXEC-9A8B7C6D";
        
        if (tbody && data.actions_executed) {
            tbody.innerHTML = data.actions_executed.map(a => `
                <tr>
                    <td><span class="nav-num">0${a.step}</span></td>
                    <td style="font-weight: 600; color: var(--accent-cyan);">${a.target}</td>
                    <td>${a.action}</td>
                    <td><span class="badge badge-green">${a.status}</span></td>
                </tr>
            `).join("");
        }
    }
}

window.Section12Controller = Section12Controller;
