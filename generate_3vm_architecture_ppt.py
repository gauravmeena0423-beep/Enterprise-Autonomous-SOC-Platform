import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_3vm_ppt():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Theme Colors
    BG_DARK = RGBColor(10, 14, 23)        # #0a0e17
    BG_CARD = RGBColor(20, 29, 46)        # #141d2e
    CYAN = RGBColor(0, 212, 255)          # #00d4ff
    GREEN = RGBColor(0, 232, 122)         # #00e87a
    ORANGE = RGBColor(255, 159, 10)       # #ff9f0a
    RED = RGBColor(255, 59, 48)           # #ff3b30
    PURPLE = RGBColor(191, 90, 242)       # #bf5af2
    TEXT_WHITE = RGBColor(241, 245, 249)  # #f1f5f9
    TEXT_MUTED = RGBColor(148, 163, 184)  # #94a3b8

    def add_header(slide, title_text, category_text="ENTERPRISE SOC ARCHITECTURE"):
        # Background
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_DARK
        bg.line.color.rgb = BG_DARK
        
        # Category Banner
        txBox = slide.shapes.add_textbox(Inches(0.6), Inches(0.4), Inches(12), Inches(0.4))
        tf = txBox.text_frame
        p = tf.paragraphs[0]
        p.text = category_text.upper()
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = CYAN
        
        # Title
        txBox2 = slide.shapes.add_textbox(Inches(0.6), Inches(0.7), Inches(12), Inches(0.8))
        tf2 = txBox2.text_frame
        p2 = tf2.paragraphs[0]
        p2.text = title_text
        p2.font.size = Pt(26)
        p2.font.bold = True
        p2.font.color.rgb = TEXT_WHITE

    def add_card(slide, left, top, width, height, title, items, border_color=CYAN):
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        box.fill.solid()
        box.fill.fore_color.rgb = BG_CARD
        box.line.color.rgb = border_color
        box.line.width = Pt(2)

        txBox = slide.shapes.add_textbox(left + Inches(0.2), top + Inches(0.2), width - Inches(0.4), height - Inches(0.4))
        tf = txBox.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = border_color
        
        for item in items:
            p = tf.add_paragraph()
            p.text = "• " + item
            p.font.size = Pt(13)
            p.font.color.rgb = TEXT_WHITE
            p.space_before = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 1: Title Slide
    # -------------------------------------------------------------
    slide1 = prs.slides.add_slide(blank_layout)
    bg1 = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = BG_DARK
    
    # Title Box
    tbox = slide1.shapes.add_textbox(Inches(1), Inches(2.2), Inches(11.333), Inches(3))
    tf1 = tbox.text_frame
    p1 = tf1.paragraphs[0]
    p1.text = "ENTERPRISE 3-VM SOC & DFIR LAB"
    p1.font.size = Pt(36)
    p1.font.bold = True
    p1.font.color.rgb = CYAN
    
    p2 = tf1.add_paragraph()
    p2.text = "Autonomous 28-Layer Security Fabric via Virtualized Cluster & Host API"
    p2.font.size = Pt(22)
    p2.font.color.rgb = TEXT_WHITE
    p2.space_before = Pt(14)

    p3 = tf1.add_paragraph()
    p3.text = "Architectural Blueprint & Inter-VM Communication Guide for HR & Leadership"
    p3.font.size = Pt(15)
    p3.font.color.rgb = GREEN
    p3.space_before = Pt(28)

    # -------------------------------------------------------------
    # SLIDE 2: Executive Summary (Why 3 VMs?)
    # -------------------------------------------------------------
    slide2 = prs.slides.add_slide(blank_layout)
    add_header(slide2, "Executive Summary: Why a 3-VM Cluster?", "01. ARCHITECTURAL VISION")
    
    add_card(slide2, Inches(0.6), Inches(1.8), Inches(3.8), Inches(4.8), "1. Consolidating 28 Layers", [
        "In industry, 28 security tools run on separate server racks.",
        "Our design bundles them into 3 optimized Linux distros.",
        "Security Onion bundles SIEM, IDS, Zeek & CyberChef in one install.",
        "Zero hardware sprawl while maintaining 100% enterprise depth."
    ], CYAN)

    add_card(slide2, Inches(4.7), Inches(1.8), Inches(3.8), Inches(4.8), "2. Autonomous Automation", [
        "No manual human alert triage required 24/7.",
        "VM 2 (Shuffle SOAR) acts as a robotic security analyst.",
        "Automatically queries VirusTotal & AbuseIPDB in milliseconds.",
        "Injects firewall block rules into VM 1 in < 15 seconds."
    ], ORANGE)

    add_card(slide2, Inches(8.8), Inches(1.8), Inches(3.9), Inches(4.8), "3. Host Laptop Management", [
        "Your physical laptop acts as the C-Suite Command Center.",
        "Runs Python Flask REST API cleanly decoupled from VMs.",
        "Pulls real-time telemetry from VM 2 over secure local network.",
        "Displays 28 modular sections without screen congestion."
    ], GREEN)

    # -------------------------------------------------------------
    # SLIDE 3: Visual Topology Diagram
    # -------------------------------------------------------------
    slide3 = prs.slides.add_slide(blank_layout)
    add_header(slide3, "Master Visual Topology: How The 4 Nodes Connect", "02. NETWORK TOPOLOGY")

    # Draw VM 1 Box
    add_card(slide3, Inches(0.5), Inches(1.8), Inches(2.8), Inches(4.8), "VM 1: FIREWALL", [
        "pfSense / OPNsense",
        "Suricata Wire IDS",
        "pfBlockerNG",
        "IP: 192.168.10.1",
        "Role: Edge Guard"
    ], RED)

    # Draw Arrow 1
    tbox_a1 = slide3.shapes.add_textbox(Inches(3.4), Inches(3.5), Inches(0.8), Inches(0.8))
    tbox_a1.text_frame.text = "➔\nSPAN / IDS"
    tbox_a1.text_frame.paragraphs[0].font.color.rgb = CYAN
    tbox_a1.text_frame.paragraphs[0].font.size = Pt(12)

    # Draw VM 2 Box
    add_card(slide3, Inches(4.3), Inches(1.8), Inches(3.0), Inches(4.8), "VM 2: SIEM BRAIN", [
        "Wazuh SIEM Core",
        "Shuffle SOAR Robot",
        "TheHive Cases",
        "IP: 192.168.10.100",
        "Role: Central AI"
    ], PURPLE)

    # Draw Arrow 2
    tbox_a2 = slide3.shapes.add_textbox(Inches(7.4), Inches(3.5), Inches(0.8), Inches(0.8))
    tbox_a2.text_frame.text = "➔\nREST API"
    tbox_a2.text_frame.paragraphs[0].font.color.rgb = GREEN
    tbox_a2.text_frame.paragraphs[0].font.size = Pt(12)

    # Draw Physical Laptop Box
    add_card(slide3, Inches(8.3), Inches(1.8), Inches(4.5), Inches(4.8), "PHYSICAL LAPTOP (HOST)", [
        "Python Flask API Server (Port 5000)",
        "28-Section Modular Web Dashboard",
        "Fetches Live Telemetry from VM 2",
        "Executes Live Threat Intel Enrichment",
        "Role: Executive Command Center"
    ], GREEN)

    # -------------------------------------------------------------
    # SLIDE 4: Inter-VM Networking Basis (HOW they talk)
    # -------------------------------------------------------------
    slide4 = prs.slides.add_slide(blank_layout)
    add_header(slide4, "Inter-VM Networking Basis: VirtualBox Subnets & VLANs", "03. NETWORK CONNECTIVITY BASIS")

    add_card(slide4, Inches(0.6), Inches(1.8), Inches(5.8), Inches(4.8), "VirtualBox Adapter Configuration", [
        "Adapter 1 (NAT / Bridged): Provides internet access to VMs for live VirusTotal, AbuseIPDB, and MISP threat intel updates.",
        "Adapter 2 (Internal Network 'intnet-soc'): A private, isolated virtual switch connecting VM 1, VM 2, and VM 3 together.",
        "Adapter 3 (Host-Only Adapter): Allows your Physical Laptop (Host OS) to securely communicate with VM 2's API on subnet 192.168.56.0/24."
    ], CYAN)

    add_card(slide4, Inches(6.8), Inches(1.8), Inches(5.9), Inches(4.8), "VLAN Segmentation Strategy (§02)", [
        "VLAN 10 (Prod 192.168.10.0/24): Hosts VM 2 (Wazuh SIEM & SOAR). Protected by pfSense strict ingress rules.",
        "VLAN 20 (DMZ 192.168.20.0/24): Hosts VM 3 (Honeypot & Target). Completely isolated; no outbound routing to VLAN 10.",
        "VLAN 30 (Management): Exclusive encrypted tunnel for Physical Laptop Python API to ingest data from Wazuh."
    ], ORANGE)

    # -------------------------------------------------------------
    # SLIDE 5: Protocol & API Interconnection Matrix
    # -------------------------------------------------------------
    slide5 = prs.slides.add_slide(blank_layout)
    add_header(slide5, "Protocol & Port Interconnection Matrix", "04. PROTOCOL ARCHITECTURE")

    # Table creation
    rows, cols = 6, 5
    table_shape = slide5.shapes.add_table(rows, cols, Inches(0.6), Inches(1.8), Inches(12.1), Inches(4.5))
    table = table_shape.table

    headers = ["Source Node", "Destination Node", "Port / Protocol", "Data Transmitted", "Security Basis"]
    data = [
        ["VM 3 (Target/Honeypot)", "VM 2 (Wazuh SIEM)", "Port 1514/1515 (TCP)", "Encrypted Auditd & Sysmon Logs", "TLS / AES-256 Agent Auth"],
        ["VM 1 (pfSense IDS)", "VM 2 (Logstash/ELK)", "Port 5044 (TCP)", "Suricata EVE JSON IDS Alerts", "Mutual TLS (mTLS) §19"],
        ["VM 2 (Wazuh SIEM)", "VM 2 (Shuffle SOAR)", "Port 5001 (HTTP/REST)", "Critical P1 Alert Webhook Payloads", "Local Loopback Token"],
        ["VM 2 (Shuffle SOAR)", "VM 1 (pfSense API)", "Port 443 (HTTPS)", "Automated 'Deny Ingress' Block Rule", "API Client Token (§01)"],
        ["Physical Laptop (Host)", "VM 2 (Wazuh API)", "Port 55000 / 9000", "Live SOC Stats & TheHive Case Sync", "Host-Only Private Subnet"]
    ]

    for col_idx, text in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.text = text
        cell.fill.solid()
        cell.fill.fore_color.rgb = BG_CARD
        for p in cell.text_frame.paragraphs:
            p.font.bold = True
            p.font.size = Pt(13)
            p.font.color.rgb = CYAN

    for row_idx, row_data in enumerate(data):
        for col_idx, text in enumerate(row_data):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = text
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(15, 22, 35) if row_idx % 2 == 0 else BG_CARD
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(11)
                p.font.color.rgb = TEXT_WHITE

    # -------------------------------------------------------------
    # SLIDE 6: How Physical Laptop Manages Everything
    # -------------------------------------------------------------
    slide6 = prs.slides.add_slide(blank_layout)
    add_header(slide6, "Physical Laptop Role: The C-Suite Command Center", "05. HOST MANAGEMENT")

    add_card(slide6, Inches(0.6), Inches(1.8), Inches(5.8), Inches(4.8), "Decoupled Python REST Backend", [
        "Runs Lightweight Flask Server (app.py) on Port 5000.",
        "Acts as the bridge between browser UI and VM virtual network.",
        "Stores all API keys securely in 'backend/.env' file.",
        "Executes live threat intelligence lookups against VirusTotal, AbuseIPDB, and Shodan without taxing VM CPU resources."
    ], GREEN)

    add_card(slide6, Inches(6.8), Inches(1.8), Inches(5.9), Inches(4.8), "28-Section Uncongested Web UI", [
        "Runs in standard browser (index.html) with zero congestion.",
        "Left sidebar cleanly divides all 28 architectural modules.",
        "Fetches live stats from Python API (http://localhost:5000/api/stats).",
        "Allows analyst to trigger SOAR automated containment playbooks with a single button click from the host laptop!"
    ], PURPLE)

    # -------------------------------------------------------------
    # SLIDE 7: Autonomous Attack Response Walkthrough
    # -------------------------------------------------------------
    slide7 = prs.slides.add_slide(blank_layout)
    add_header(slide7, "Live Attack Walkthrough: Sub-15s Automated Containment", "06. AUTONOMOUS SLA WORKFLOW")

    add_card(slide7, Inches(0.5), Inches(1.8), Inches(2.8), Inches(4.8), "STEP 1: THE ATTACK", [
        "Hackers launch SSH brute force against VM 3 honeypot.",
        "Over 10 failed login attempts occur in 5 seconds.",
        "Event ID 4625 / auth.log generated."
    ], RED)

    add_card(slide7, Inches(3.6), Inches(1.8), Inches(2.8), Inches(4.8), "STEP 2: SIEM DETECTION", [
        "Wazuh Agent on VM 3 ships logs to VM 2.",
        "Sigma Rule T1110 matches attack pattern.",
        "Wazuh fires P1 Critical Alert webhook."
    ], ORANGE)

    add_card(slide7, Inches(6.7), Inches(1.8), Inches(2.8), Inches(4.8), "STEP 3: SOAR ROBOT", [
        "Shuffle SOAR on VM 2 receives webhook.",
        "Queries AbuseIPDB API -> Confidence 98%.",
        "Opens Case in TheHive -> Calls pfSense API."
    ], PURPLE)

    add_card(slide7, Inches(9.8), Inches(1.8), Inches(3.0), Inches(4.8), "STEP 4: HOST LAPTOP UI", [
        "pfSense on VM 1 blocks IP instantly.",
        "Host Laptop UI top banner turns glowing RED.",
        "Analyst sees 'CONTAINED IN 1.4s SLA' on dashboard!"
    ], GREEN)

    # -------------------------------------------------------------
    # SLIDE 8: Deep Dive — VM 1 (pfSense & Suricata)
    # -------------------------------------------------------------
    slide8 = prs.slides.add_slide(blank_layout)
    add_header(slide8, "VM 1 Deep Dive: Perimeter Defense & Wire IDS (§01, §02, §07)", "07. NODE 1 SPECIFICATION")

    add_card(slide8, Inches(0.6), Inches(1.8), Inches(5.8), Inches(4.8), "Core Capabilities", [
        "Stateful packet inspection across WAN/LAN/DMZ interfaces.",
        "Suricata inline IPS running 30,000+ Emerging Threats rules.",
        "Zeek NSM extracting downloaded files and DNS query logs.",
        "REST API enabled on port 443 for automated SOAR rule injection."
    ], CYAN)

    add_card(slide8, Inches(6.8), Inches(1.8), Inches(5.9), Inches(4.8), "Why It's Essential for HR to Know", [
        "Proves candidate understands enterprise network routing.",
        "Demonstrates wire-speed threat detection before endpoint compromise.",
        "Shows mastery of automated firewall remediation APIs."
    ], BLUE if 'BLUE' in locals() else CYAN)

    # -------------------------------------------------------------
    # SLIDE 9: Deep Dive — VM 2 (Wazuh, Shuffle, TheHive)
    # -------------------------------------------------------------
    slide9 = prs.slides.add_slide(blank_layout)
    add_header(slide9, "VM 2 Deep Dive: SIEM, SOAR & Case Management (§06, §12, §15)", "08. NODE 2 SPECIFICATION")

    add_card(slide9, Inches(0.6), Inches(1.8), Inches(5.8), Inches(4.8), "Core Capabilities", [
        "Wazuh SIEM central server ingesting 10,000+ EPS.",
        "Elasticsearch machine learning anomaly detection pipeline.",
        "Shuffle no-code SOAR executing automated response workflows.",
        "TheHive case management board tracking analyst investigation SLAs."
    ], PURPLE)

    add_card(slide9, Inches(6.8), Inches(1.8), Inches(5.9), Inches(4.8), "Why It's Essential for HR to Know", [
        "Proves candidate can build AI-driven SIEM pipelines.",
        "Shows ability to eliminate human analyst fatigue via SOAR.",
        "Demonstrates understanding of NIST SP 800-61 incident tracking."
    ], GREEN)

    # -------------------------------------------------------------
    # SLIDE 10: Deep Dive — VM 3 (Target & Deception Grid)
    # -------------------------------------------------------------
    slide10 = prs.slides.add_slide(blank_layout)
    add_header(slide10, "VM 3 Deep Dive: Deception Grid & Purple Team (§13, §14)", "09. NODE 3 SPECIFICATION")

    add_card(slide10, Inches(0.6), Inches(1.8), Inches(5.8), Inches(4.8), "Core Capabilities", [
        "T-Pot multi-honeypot suite (Cowrie SSH, Dionaea SMB/HTTP).",
        "Linux kernel auditing via Auditd rules (/etc/audit/rules.d).",
        "Wazuh FIM (File Integrity Monitoring) checking /etc/shadow.",
        "Dedicated target box for running Atomic Red Team simulations."
    ], ORANGE)

    add_card(slide10, Inches(6.8), Inches(1.8), Inches(5.9), Inches(4.8), "Why It's Essential for HR to Know", [
        "Proves candidate validates defenses using real attack emulations.",
        "Demonstrates proactive early-warning deception engineering.",
        "Shows mastery of Linux kernel security and rootkit detection."
    ], RED)

    # -------------------------------------------------------------
    # SLIDE 11: Hardware Specs & Optimization Table
    # -------------------------------------------------------------
    slide11 = prs.slides.add_slide(blank_layout)
    add_header(slide11, "Hardware Allocation: Why This Fits on 1 Standard Laptop", "10. RESOURCE OPTIMIZATION")

    rows, cols = 5, 5
    table_shape11 = slide11.shapes.add_table(rows, cols, Inches(0.6), Inches(1.8), Inches(12.1), Inches(4.5))
    t11 = table_shape11.table

    headers11 = ["System Node", "OS / Distro", "CPU Cores", "RAM Allocation", "Storage / Disk"]
    data11 = [
        ["VM 1 (Firewall/IDS)", "pfSense 2.7 / FreeBSD", "2 vCPU", "2.0 GB RAM", "20 GB NVMe"],
        ["VM 2 (SIEM/SOAR Brain)", "Ubuntu 22.04 LTS", "4 vCPU", "6.0 GB RAM", "50 GB NVMe"],
        ["VM 3 (Honeypot/Target)", "Ubuntu / T-Pot Distro", "2 vCPU", "2.0 GB RAM", "25 GB NVMe"],
        ["Physical Laptop (Host)", "Windows 11 (Host OS)", "Reserved (4+ Cores)", "6.0 GB Reserved", "100 GB Total Lab Space"]
    ]

    for col_idx, text in enumerate(headers11):
        cell = t11.cell(0, col_idx)
        cell.text = text
        cell.fill.solid()
        cell.fill.fore_color.rgb = BG_CARD
        for p in cell.text_frame.paragraphs:
            p.font.bold = True
            p.font.size = Pt(13)
            p.font.color.rgb = CYAN

    for row_idx, row_data in enumerate(data11):
        for col_idx, text in enumerate(row_data):
            cell = t11.cell(row_idx + 1, col_idx)
            cell.text = text
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(15, 22, 35) if row_idx % 2 == 0 else BG_CARD
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(12)
                p.font.color.rgb = TEXT_WHITE

    # -------------------------------------------------------------
    # SLIDE 12: Conclusion — Why Hire This Candidate?
    # -------------------------------------------------------------
    slide12 = prs.slides.add_slide(blank_layout)
    add_header(slide12, "Conclusion: Why This Architecture Proves Top-Level Readiness", "11. CAREER VALUE PROPOSITION")

    add_card(slide12, Inches(0.6), Inches(1.8), Inches(3.8), Inches(4.8), "1. Full-Stack Mastery", [
        "Candidate is not just a dashboard observer.",
        "Architects network subnets, kernel rules, Python APIs, and frontend UI.",
        "Bridges the gap between infrastructure and software engineering."
    ], CYAN)

    add_card(slide12, Inches(4.7), Inches(1.8), Inches(3.8), Inches(4.8), "2. Proven Cost Efficiency", [
        "Demonstrates how to compress 28 enterprise tools into 3 VMs.",
        "Understands hardware optimization and virtual switch routing.",
        "Ready to build or optimize corporate SOC infrastructure from day one."
    ], GREEN)

    add_card(slide12, Inches(8.8), Inches(1.8), Inches(3.9), Inches(4.8), "3. Autonomous Automation", [
        "Builds self-healing networks with sub-15 second SOAR SLAs.",
        "Eliminates analyst alert fatigue with smart API enrichment.",
        "The exact modern skillset demanded by Fortune 500 security teams."
    ], PURPLE)

    # Save Presentation
    output_path = os.path.join(os.getcwd(), "Enterprise_3VM_Lab_Architecture_HR_PPT.pptx")
    prs.save(output_path)
    print(f"[SUCCESS] 12-Slide 3-VM Architecture PPTX saved to: {output_path}")

if __name__ == "__main__":
    create_3vm_ppt()
