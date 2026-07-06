// ==============================================================================
// ENTERPRISE SOC & DFIR PLATFORM — SECTION 01 JS CONTROLLER
// ==============================================================================
// Module: frontend/js/modules/sec_01_topology.js
// Description: Decoupled frontend controller handling network topology ping
//              diagnostics and cluster node status updates.
// ==============================================================================

class Section01Controller {
    /**
     * Pings all VM cluster nodes and updates UI status badges.
     */
    static async pingAllNodes() {
        const hostBadge = document.getElementById("status-host");
        const vm1Badge = document.getElementById("status-vm1");
        const vm2Badge = document.getElementById("status-vm2");
        const vm3Badge = document.getElementById("status-vm3");

        // Set to checking state
        [hostBadge, vm1Badge, vm2Badge, vm3Badge].forEach(b => {
            if (b) {
                b.innerText = "⌛ PINGING...";
                b.className = "badge badge-orange";
            }
        });

        try {
            const data = await SOCAPIClient.getSystemNodes();
            if (data.nodes) {
                data.nodes.forEach(n => {
                    let targetBadge = null;
                    if (n.node_id === "HOST-00") targetBadge = hostBadge;
                    if (n.node_id === "VM-01") targetBadge = vm1Badge;
                    if (n.node_id === "VM-02") targetBadge = vm2Badge;
                    if (n.node_id === "VM-03") targetBadge = vm3Badge;

                    if (targetBadge) {
                        targetBadge.innerText = `${n.status} (${n.ping_ms || 0.8}ms)`;
                        targetBadge.className = n.status === "ONLINE" ? "badge badge-green" : "badge badge-red";
                    }
                });
            }
        } catch (err) {
            console.error("[SEC-01] Ping error:", err);
        }
    }
}

window.Section01Controller = Section01Controller;
