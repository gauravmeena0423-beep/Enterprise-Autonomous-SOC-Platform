# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — EMAIL SECURITY & PHISHING SERVICE
# ==============================================================================
# Module: backend/services/phishing_email_service.py
# Layer Mapping: Section 18 (Email Security) & Section 22 (Phishing Simulations)
# ==============================================================================

import time
import random

class PhishingEmailService:
    def __init__(self):
        self.emails = [
            {
                "id": "EML-101",
                "sender": "security-update@micros0ft-support.com",
                "subject": "URGENT: Your Office365 Password Expires in 2 Hours",
                "recipient": "gaura@company.lan",
                "timestamp": "Today, 04:12 AM",
                "spf_status": "FAIL (IP 185.220.101.5 not authorized for micros0ft-support.com)",
                "dkim_status": "FAIL (Signature invalid)",
                "dmarc_status": "REJECT_SUGGESTED",
                "verdict": "PHISHING / CREDENTIAL HARVESTING",
                "risk_score": 98,
                "defanged_url": "hxxps://micros0ft-support[.]com/login/auth[.]php?user=gaura",
                "indicators": ["Lookalike Domain (0 instead of o)", "Urgency / Threat Tone", "SPF/DKIM Auth Failure"]
            },
            {
                "id": "EML-102",
                "sender": "invoice-auto@billing-finance-secure.net",
                "subject": "Overdue Invoice #INV-88912 - Legal Action Notice",
                "recipient": "finance@company.lan",
                "timestamp": "Yesterday, 11:30 PM",
                "spf_status": "SOFTFAIL",
                "dkim_status": "PASS",
                "dmarc_status": "QUARANTINE",
                "verdict": "MALICIOUS ATTACHMENT (Macro DOCX)",
                "risk_score": 89,
                "defanged_url": "Attachment: Invoice_88912_OVERDUE[.]docm",
                "indicators": ["VBA Macro Embedded", "External Unrecognized Sender", "Financial Coercion"]
            },
            {
                "id": "EML-103",
                "sender": "hr-notifications@company.lan",
                "subject": "Q3 Performance Review Schedule & Bonus Guidelines",
                "recipient": "all-staff@company.lan",
                "timestamp": "Yesterday, 09:00 AM",
                "spf_status": "PASS (Internal Mail Server 10.205.10.5)",
                "dkim_status": "PASS (Valid 2048-bit RSA key)",
                "dmarc_status": "PASS",
                "verdict": "CLEAN / BENIGN INTERNAL EMAIL",
                "risk_score": 2,
                "defanged_url": "hxxps://intranet[.]company[.]lan/hr/q3-reviews",
                "indicators": ["Valid Internal DKIM Signature", "Known Corporate IP", "No Suspicious Links"]
            }
        ]

        self.campaigns = [
            {
                "id": "CAMP-2026-Q3",
                "name": "Q3 Mandatory Password Reset Simulation",
                "target_department": "All Employees (240 targets)",
                "template": "Fake IT Helpdesk - Password Expiry Notice",
                "status": "COMPLETED",
                "sent": 240,
                "opened": 182,
                "clicked_link": 34,
                "submitted_credentials": 12,
                "reported_to_soc": 148,
                "click_rate": "14.1%",
                "report_rate": "61.6%"
            },
            {
                "id": "CAMP-2026-FIN",
                "name": "Targeted Spear-Phishing - Wire Transfer Simulation",
                "target_department": "Finance & Accounting (18 targets)",
                "template": "CEO Urgent Wire Request",
                "status": "ACTIVE NOW",
                "sent": 18,
                "opened": 15,
                "clicked_link": 2,
                "submitted_credentials": 0,
                "reported_to_soc": 13,
                "click_rate": "11.1%",
                "report_rate": "72.2%"
            }
        ]

    def get_emails(self) -> list:
        return self.emails

    def analyze_raw_header(self, raw_header: str) -> dict:
        time.sleep(0.3)
        is_suspicious = any(kw in raw_header.lower() for kw in ["login", "verify", "account", "password", "bank", "urgent", "0ffice", "micros0ft"])
        score = 95 if is_suspicious else 15
        verdict = "HIGH RISK PHISHING DETECTED" if score > 70 else "BENIGN EMAIL HEADER"
        return {
            "status": "SUCCESS",
            "score": score,
            "verdict": verdict,
            "spf": "FAIL (Spoofed Origin)" if score > 70 else "PASS",
            "dkim": "FAIL (Missing Signature)" if score > 70 else "PASS",
            "extracted_urls": ["hxxps://suspicious-redirect[.]ru/auth"] if score > 70 else ["hxxps://legitimate-site[.]com"]
        }

    def get_campaigns(self) -> list:
        return self.campaigns

    def launch_campaign(self, name: str, dept: str) -> dict:
        new_camp = {
            "id": f"CAMP-{random.randint(100, 999)}",
            "name": name or "Ad-Hoc Phishing Simulation",
            "target_department": dept or "Engineering Staff",
            "template": "Cloud Storage File Share Alert",
            "status": "ACTIVE NOW",
            "sent": 45,
            "opened": 4,
            "clicked_link": 0,
            "submitted_credentials": 0,
            "reported_to_soc": 3,
            "click_rate": "0.0%",
            "report_rate": "6.6%"
        }
        self.campaigns.insert(0, new_camp)
        return {"status": "SUCCESS", "message": "Phishing simulation campaign launched!", "campaign": new_camp}
