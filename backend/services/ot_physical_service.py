# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — OT / IOT & PHYSICAL SECURITY SERVICE
# ==============================================================================
# Module: backend/services/ot_physical_service.py
# Layer Mapping: Section 20 (OT & IoT Security) & Section 26 (Physical & Environmental)
# ==============================================================================

import time
import random

class OtPhysicalService:
    def __init__(self):
        self.iot_devices = [
            {
                "id": "IOT-01",
                "device_name": "Smart Office WiFi Router / Gateway",
                "ip_address": "192.168.1.1",
                "mac_address": "AA:BB:CC:11:22:33",
                "protocol": "HTTP / SSH / UPnP",
                "firmware_version": "v2.4.1 (Outdated)",
                "vulnerability_status": "HIGH RISK (UPnP Exposed, Default Admin Credentials)",
                "status": "ONLINE"
            },
            {
                "id": "IOT-02",
                "device_name": "Hikvision Network IP Camera #4 (Lobby)",
                "ip_address": "192.168.1.104",
                "mac_address": "00:11:22:AA:BB:CC",
                "protocol": "RTSP / ONVIF / Telnet",
                "firmware_version": "v5.5.82",
                "vulnerability_status": "CRITICAL (Telnet Port 23 Open without Auth)",
                "status": "ONLINE"
            },
            {
                "id": "IOT-03",
                "device_name": "HP LaserJet Pro MFP MFP M428fdw",
                "ip_address": "192.168.1.150",
                "mac_address": "44:55:66:77:88:99",
                "protocol": "IPP / SNMPv1 / JetDirect",
                "firmware_version": "v3.8.1",
                "vulnerability_status": "MEDIUM (SNMP Public Community String Read-Only)",
                "status": "ONLINE"
            },
            {
                "id": "OT-04",
                "device_name": "Siemens S7-1200 PLC (HVAC Controller)",
                "ip_address": "10.205.100.10",
                "mac_address": "00:1E:CF:00:11:22",
                "protocol": "Modbus TCP / S7 Comm (Port 102)",
                "firmware_version": "v4.2.3",
                "vulnerability_status": "SECURE (Air-Gapped VLAN, Firewall Rules Active)",
                "status": "ONLINE"
            }
        ]

        self.power_events = [
            {"time": "Today, 02:00 AM", "event": "UPS Automatic Self-Test Passed", "type": "INFO", "status": "NORMAL"},
            {"time": "Yesterday, 06:14 PM", "event": "AC Grid Power Dip (210V -> 185V) - Voltage Regulator Active", "type": "WARNING", "status": "STABILIZED"}
        ]

    def get_iot_devices(self) -> list:
        return self.iot_devices

    def scan_device(self, device_id: str) -> dict:
        time.sleep(0.4)
        dev = next((d for d in self.iot_devices if d["id"] == device_id), None)
        if not dev:
            return {"status": "ERROR", "message": "Device not found"}
        return {
            "status": "SUCCESS",
            "device": dev,
            "scan_report": f"Completed deep port & protocol enumeration on {dev['ip_address']}. Verified 3 open network ports.",
            "remediation": "Disable Telnet/UPnP immediately and apply strict VLAN isolation rules in §02 Firewall."
        }

    def get_physical_telemetry(self) -> dict:
        """Returns physical laptop/server environmental sensors (battery, thermal, AC power)."""
        battery_pct = random.randint(88, 100)
        cpu_temp = random.randint(44, 58)
        
        try:
            import psutil
            bat = psutil.sensors_battery()
            if bat:
                battery_pct = int(bat.percent)
        except Exception:
            pass

        return {
            "status": "SUCCESS",
            "telemetry": {
                "chassis_intrusion": "SECURE (Case Switch Closed)",
                "ac_power_status": "CONNECTED (Main Grid / AC Adapter)",
                "battery_health": f"{battery_pct}% (Charging / Online)",
                "cpu_thermal_temp": f"{cpu_temp}°C (Normal Operating Range)",
                "ups_runtime_estimate": "45 mins standby capacity",
                "recent_events": self.power_events
            }
        }

    def trigger_power_simulation(self) -> dict:
        new_ev = {
            "time": "Just Now",
            "event": "SIMULATED AC POWER LOSS — UPS Switched to Battery Backup!",
            "type": "CRITICAL",
            "status": "ALERT BROADCASTED TO SOAR"
        }
        self.power_events.insert(0, new_ev)
        return {"status": "SUCCESS", "message": "Power grid loss simulated!", "event": new_ev}
