// ==============================================================================
// ENTERPRISE SOC & DFIR PLATFORM — SECTION 16 JS CONTROLLER
// ==============================================================================
// Module: frontend/js/modules/sec_16_enrichment.js
// Description: Decoupled frontend controller handling DOM interactions and
//              asynchronous API fetches for Section 16 indicator enrichment.
// ==============================================================================

class Section16Controller {
    /**
     * Executes real-time indicator enrichment by calling API client.
     */
    static async runEnrichment() {
        const inputEl = document.getElementById("sec16-ip-input");
        const ip = inputEl ? inputEl.value.trim() : "185.220.101.45";
        
        const container = document.getElementById("sec16-results-container");
        const btn = document.getElementById("sec16-enrich-btn");
        const modeBadge = document.getElementById("enrich-mode-badge");
        
        if (!container || !btn) return;

        // Show loading state
        const originalText = btn.innerHTML;
        btn.innerHTML = "⌛ QUERYING LIVE THREAT APIS...";
        btn.disabled = true;
        container.style.display = "block";

        try {
            const data = await SOCAPIClient.enrichIP(ip);
            this.renderResults(data);
            
            if (modeBadge) {
                modeBadge.innerText = data.is_real_api_mode ? "LIVE GLOBAL API MODE" : "SIMULATION FALLBACK MODE";
                modeBadge.className = data.is_real_api_mode ? "badge badge-green" : "badge badge-orange";
            }
        } catch (err) {
            console.error("[SEC-16] Enrichment execution error:", err);
            alert("Error querying enrichment API. See console for details.");
        } finally {
            btn.innerHTML = originalText;
            btn.disabled = false;
        }
    }

    /**
     * Renders backend JSON response into UI card DOM elements.
     */
    static renderResults(data) {
        // Verdict Banner
        const bannerTitle = document.getElementById("sec16-verdict-title");
        const bannerSub = document.getElementById("sec16-verdict-sub");
        const bannerEl = document.getElementById("sec16-verdict-banner");
        
        if (bannerTitle) bannerTitle.innerText = `${data.verdict} (RISK SCORE: ${data.composite_risk_score}/100)`;
        if (bannerSub) bannerSub.innerText = `Target IP ${data.target_ip} latency: ${data.total_latency_ms}ms. Sources: VT, AbuseIPDB, Shodan.`;
        if (bannerEl) {
            bannerEl.style.borderLeftColor = data.composite_risk_score >= 80 ? "#ff3b30" : (data.composite_risk_score >= 40 ? "#ff9f0a" : "#00e87a");
        }

        // VirusTotal Card
        const vt = data.intelligence_sources?.virustotal || {};
        const vtScoreBadge = document.getElementById("vt-score-badge");
        const vtMalCount = document.getElementById("vt-malicious-count");
        const vtCountry = document.getElementById("vt-country");
        const vtHarmless = document.getElementById("vt-harmless");
        
        if (vtScoreBadge) vtScoreBadge.innerText = `Score: ${vt.risk_score_100 || 0}/100`;
        if (vtMalCount) vtMalCount.innerText = `${vt.analysis_stats?.malicious || 0} / ${sumStats(vt.analysis_stats)}`;
        if (vtCountry) vtCountry.innerText = `${vt.country || "Unknown"} (${vt.owner_as || "Unknown ASN"})`;
        if (vtHarmless) vtHarmless.innerText = `${vt.analysis_stats?.harmless || 0} clean engines`;

        // AbuseIPDB Card
        const abuse = data.intelligence_sources?.abuseipdb || {};
        const abuseScoreBadge = document.getElementById("abuse-score-badge");
        const abuseReports = document.getElementById("abuse-total-reports");
        const abuseIsp = document.getElementById("abuse-isp");
        const abuseUsage = document.getElementById("abuse-usage");
        
        if (abuseScoreBadge) abuseScoreBadge.innerText = `Abuse: ${abuse.abuse_confidence_score || 0}%`;
        if (abuseReports) abuseReports.innerText = abuse.total_reports || 0;
        if (abuseIsp) abuseIsp.innerText = `${abuse.isp || "Unknown"} (${abuse.domain || "N/A"})`;
        if (abuseUsage) abuseUsage.innerText = abuse.usage_type || "N/A";

        // Shodan Card
        const shodan = data.intelligence_sources?.shodan || {};
        const shodanPortBadge = document.getElementById("shodan-port-badge");
        const shodanCveCount = document.getElementById("shodan-cve-count");
        const shodanOs = document.getElementById("shodan-os");
        const shodanPorts = document.getElementById("shodan-ports");
        const shodanTopCve = document.getElementById("shodan-top-cve");
        
        if (shodanPortBadge) shodanPortBadge.innerText = `${shodan.port_count || 0} Open Ports`;
        if (shodanCveCount) shodanCveCount.innerText = `${shodan.cve_count || 0} CVEs`;
        if (shodanOs) shodanOs.innerText = shodan.operating_system || "Unknown OS";
        if (shodanPorts) shodanPorts.innerText = (shodan.open_ports || []).join(", ") || "None";
        if (shodanTopCve) shodanTopCve.innerText = (shodan.known_cve_vulnerabilities || [])[0] || "No known CVEs";

        // Raw JSON Output
        const jsonEl = document.getElementById("sec16-raw-json");
        if (jsonEl) jsonEl.innerText = JSON.stringify(data, null, 2);
    }
}

function sumStats(stats = {}) {
    return (stats.malicious || 0) + (stats.suspicious || 0) + (stats.harmless || 0) + (stats.undetected || 0) || 68;
}

// Export for window access
window.Section16Controller = Section16Controller;
