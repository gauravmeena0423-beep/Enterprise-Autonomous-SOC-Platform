// ==============================================================================
// ENTERPRISE SOC & DFIR PLATFORM — FRONTEND MASTER CONTROLLER
// ==============================================================================
// Module: frontend/js/app.js
// Description: Manages application state, view routing, and dynamic HTML
//              module loading across all 28 architectural layers.
// ==============================================================================

document.addEventListener("DOMContentLoaded", async () => {
    console.log("[APP] Initializing Enterprise SOC Command Center v2.0-PROD...");
    
    // Load initial HTML view templates for fully coded sections
    await loadViewTemplate("23", "views/sec_23_dashboards_visualization.html");
    await loadViewTemplate("01", "views/sec_01_network_topology.html");
    await loadViewTemplate("02", "views/sec_02_perimeter_defense.html");
    await loadViewTemplate("03", "views/sec_03_iam_active_directory.html");
    await loadViewTemplate("04", "views/sec_04_endpoint_windows.html");
    await loadViewTemplate("05", "views/sec_05_cloud_architecture.html");
    await loadViewTemplate("06", "views/sec_06_siem_log_management.html");
    await loadViewTemplate("07", "views/sec_07_network_monitoring.html");
    await loadViewTemplate("08", "views/sec_08_detection_engineering.html");
    await loadViewTemplate("09", "views/sec_09_threat_intelligence.html");
    await loadViewTemplate("10", "views/sec_10_vulnerability_mgmt.html");
    await loadViewTemplate("11", "views/sec_11_dfir_forensics.html");
    await loadViewTemplate("12", "views/sec_12_soar_case_management.html");
    await loadViewTemplate("13", "views/sec_13_purple_team.html");
    await loadViewTemplate("14", "views/sec_14_deception_technology.html");
    await loadViewTemplate("15", "views/sec_15_insider_threat.html");
    await loadViewTemplate("16", "views/sec_16_indicator_enrichment.html");
    await loadViewTemplate("17", "views/sec_17_malware_lab.html");
    await loadViewTemplate("18", "views/sec_18_email_security.html");
    await loadViewTemplate("19", "views/sec_19_dlp_privacy.html");
    await loadViewTemplate("20", "views/sec_20_ot_iot.html");
    await loadViewTemplate("21", "views/sec_21_cryptography.html");
    await loadViewTemplate("22", "views/sec_22_phishing_training.html");
    await loadViewTemplate("24", "views/sec_24_compliance_mgmt.html");
    await loadViewTemplate("25", "views/sec_25_devsecops.html");
    await loadViewTemplate("26", "views/sec_26_physical_environment.html");
    await loadViewTemplate("27", "views/sec_27_ir_warroom.html");
    await loadViewTemplate("28", "views/sec_28_executive_reports.html");
    
    // Perform backend health diagnostics
    checkAPIConnection();
    
    // Set default active tab
    switchTab("23");
});

/**
 * Asynchronously loads modular HTML templates into DOM containers without congestion.
 */
async function loadViewTemplate(sectionId, filepath) {
    const container = document.getElementById(`view-${sectionId}`);
    if (!container) return;
    
    try {
        const res = await fetch(filepath);
        if (res.ok) {
            const html = await res.text();
            container.innerHTML = html;
        }
    } catch (err) {
        console.warn(`[APP] Could not fetch template ${filepath}, using inline fallback.`);
    }
}

/**
 * Clean tab switching controller across all 28 sections without screen congestion.
 */
function switchTab(tabId) {
    // Hide all modules
    document.querySelectorAll(".view-module").forEach(el => el.classList.remove("active"));
    document.querySelectorAll(".nav-item").forEach(el => el.classList.remove("active"));

    // Activate corresponding sidebar item
    const activeNav = document.getElementById(`nav-${tabId}`);
    if (activeNav) {
        activeNav.classList.add("active");
        const titleEl = document.getElementById("current-section-title");
        if (titleEl) titleEl.innerText = activeNav.innerText.trim();
    }

    // Show target view module or generic blueprint fallback
    const targetView = document.getElementById(`view-${tabId}`);
    if (targetView && targetView.innerHTML.trim() !== "") {
        targetView.classList.add("active");
        
        // Auto refresh data when tab is clicked
        if (tabId === "02" && typeof loadPerimeterFirewallData === "function") {
            loadPerimeterFirewallData();
        } if (tabId === "03" && window.Section03Controller) {
            Section03Controller.loadIAM();
        } if (tabId === "04" && window.Section04Controller) {
            Section04Controller.refreshTelemetry();
        } if (tabId === "05" && typeof loadCloudSecurityData === "function") {
            loadCloudSecurityData();
        } if (tabId === "07" && window.Section07Controller) {
            Section07Controller.loadConnections();
        } if (tabId === "09" && window.Section09Controller) {
            Section09Controller.loadTIP();
        } if (tabId === "15" && typeof loadUEBAData === "function") {
            loadUEBAData();
        } if (tabId === "17" && typeof loadMalwareSamples === "function") {
            loadMalwareSamples();
        } if (tabId === "18" && typeof loadEmailSecurity === "function") {
            loadEmailSecurity();
        } if (tabId === "19" && typeof loadDLPData === "function") {
            loadDLPData();
        } if (tabId === "20" && typeof loadOTSecurity === "function") {
            loadOTSecurity();
        } if (tabId === "21" && typeof loadCryptoSecurity === "function") {
            loadCryptoSecurity();
        } if (tabId === "22" && typeof loadPhishingCampaigns === "function") {
            loadPhishingCampaigns();
        } if (tabId === "24" && typeof loadCISComplianceData === "function") {
            loadCISComplianceData();
        } if (tabId === "25" && typeof loadDevSecOpsPipelines === "function") {
            loadDevSecOpsPipelines();
        } if (tabId === "26" && typeof loadPhysicalEnvironment === "function") {
            loadPhysicalEnvironment();
        } if (tabId === "27" && typeof loadIRWarRoom === "function") {
            loadIRWarRoom();
        } if (tabId === "28" && typeof loadExecutiveReport === "function") {
            loadExecutiveReport();
        }
    } else {
        const genericView = document.getElementById("view-generic");


        if (genericView) {
            genericView.classList.add("active");
            genericView.querySelector("h2").innerText = `§${tabId}: ${activeNav ? activeNav.innerText.replace(/§\d+\s*/, '') : 'Architectural Module'}`;
        }
    }

    // Scroll main content to top
    const mainEl = document.querySelector(".main-content");
    if (mainEl) mainEl.scrollTop = 0;
}

/**
 * Periodically polls API diagnostic health and updates header badge.
 */
async function checkAPIConnection() {
    const dot = document.getElementById("api-status-dot");
    const txt = document.getElementById("api-status-text");
    if (!dot || !txt) return;

    const health = await SOCAPIClient.checkHealth();
    
    if (health.status === "ONLINE") {
        dot.className = "pulse-dot green";
        txt.innerText = `CONNECTED TO PYTHON ENGINE (${health.mode})`;
        txt.style.color = "#00e87a";
    } else {
        dot.className = "pulse-dot";
        txt.innerText = "PYTHON BACKEND OFFLINE (SIMULATION FALLBACK)";
        txt.style.color = "#ff9f0a";
    }
}

// Global scope mapping for onclick attributes
window.switchTab = switchTab;
