import os
import shutil

def deploy():
    src_dir = r"C:\Users\gaura\.gemini\antigravity\scratch\enterprise-soc-platform"
    dest_dir = r"C:\Users\gaura\OneDrive\Desktop\soc"
    
    os.makedirs(dest_dir, exist_ok=True)
    
    print(f"[*] Copying existing files from {src_dir} to {dest_dir}...")
    for item in os.listdir(src_dir):
        if item in ["__pycache__", ".git"] or item.startswith("~$") or item.endswith(".tmp"):
            continue
        s = os.path.join(src_dir, item)
        d = os.path.join(dest_dir, item)
        try:
            if os.path.isdir(s):
                shutil.copytree(s, d, dirs_exist_ok=True)
            else:
                shutil.copy2(s, d)
        except Exception as e:
            print(f"[!] Skipped locked file {item}: {e}")
            
    # Ensure all modular tree directories exist in the target
    dirs = [
        "backend/routes",
        "backend/services",
        "frontend/css",
        "frontend/js/api",
        "frontend/js/modules",
        "frontend/views",
        "vm1_firewall_edge/pfsense",
        "vm1_firewall_edge/suricata",
        "vm1_firewall_edge/dns",
        "vm2_siem_soar_brain/wazuh/decoders",
        "vm2_siem_soar_brain/logstash/pipeline",
        "vm2_siem_soar_brain/misp",
        "vm2_siem_soar_brain/thehive/case_templates",
        "vm3_target_deception/auditd",
        "vm3_target_deception/tpot_honeypots/cowrie",
        "vm3_target_deception/tpot_honeypots/dionaea",
        "vm3_target_deception/hardening",
        "detections/sigma",
        "detections/yara",
        "detections/wazuh_rules",
        "playbooks/shuffle",
        "playbooks/ansible/roles/auditd_deploy/tasks",
        "playbooks/ansible/roles/sysmon_deploy/tasks",
        "playbooks/ansible/inventory",
        "purple-team/atomic-red-team",
        "purple-team/caldera/adversary_profiles"
    ]
    
    for d in dirs:
        os.makedirs(os.path.join(dest_dir, d), exist_ok=True)
        
    # Ensure starter route files
    route_files = {
        "backend/routes/enrichment_routes.py": "# Route definitions for Section 16 Indicator Enrichment\n",
        "backend/routes/soar_routes.py": "# Route definitions for Section 12 SOAR Automated Containment\n",
        "backend/routes/siem_routes.py": "# Route definitions for Section 06 SIEM Telemetry & Metrics\n",
        "backend/services/virustotal_service.py": "# Decoupled API Service for VirusTotal v3 REST API\n",
        "backend/services/abuseipdb_service.py": "# Decoupled API Service for AbuseIPDB v2 REST API\n",
        "backend/services/shodan_service.py": "# Decoupled API Service for Shodan Host Intelligence\n",
        "backend/services/soar_engine_service.py": "# Decoupled Service for SOAR Playbook SLA Execution\n"
    }
    
    for filepath, content in route_files.items():
        full_path = os.path.join(dest_dir, filepath)
        if not os.path.exists(full_path):
            with open(full_path, "w", encoding="utf-8") as f:
                f.write(content)

    # Ensure 28 separated view HTML files in frontend/views
    section_names = [
        "01_network_topology", "02_perimeter_segmentation", "03_iam_active_directory",
        "04_endpoint_windows", "05_endpoint_linux", "06_siem_log_management",
        "07_network_security_nsm", "08_detection_engineering", "09_threat_intelligence",
        "10_vulnerability_management", "11_dfir_forensics", "12_soar_case_management",
        "13_purple_team_simulation", "14_deception_honeypots", "15_automation_orchestration",
        "16_indicator_enrichment", "17_email_security", "18_dns_security",
        "19_pki_certificate_auth", "20_backup_resilience", "21_asset_management_cmdb",
        "22_compliance_governance", "23_dashboards_visualization", "24_incident_lifecycle",
        "25_automated_reporting", "26_documentation_portfolio", "27_phased_build_roadmap",
        "28_suggested_repo_structure"
    ]
    
    for sec in section_names:
        view_path = os.path.join(dest_dir, f"frontend/views/sec_{sec}.html")
        mod_path = os.path.join(dest_dir, f"frontend/js/modules/sec_{sec}.js")
        
        if not os.path.exists(view_path):
            with open(view_path, "w", encoding="utf-8") as f:
                f.write(f"<!-- Section {sec.upper()} View Module -->\n<div class='module-header'><h2>Section {sec.replace('_', ' ').upper()}</h2></div>\n")
                
        if not os.path.exists(mod_path):
            with open(mod_path, "w", encoding="utf-8") as f:
                f.write(f"// JS Module Controller for Section {sec}\nconsole.log('Loaded Section {sec} controller.');\n")

    print(f"[SUCCESS] Complete 28-Layer Modular Tree deployed to: {dest_dir}")

if __name__ == "__main__":
    deploy()
