# 🖥️ VM 1: pfSense & Suricata Edge — VirtualBox Deployment Guide

Ye guide aapko batayegi ki humare banaye hue files (`config.xml`, `suricata.yaml`, `local.rules`, aur scripts) ko **VirtualBox (VMBox)** ke andar asli VM 1 me kaise load aur setup karna hai.

---

## 🛠️ Step 1: VirtualBox me VM 1 Create Karna
1. **VirtualBox Open Karo** aur **"New"** par click karo.
2. **Name:** `VM1_pfSense_Edge`
3. **Type:** `BSD` | **Version:** `FreeBSD (64-bit)`
4. **Memory (RAM):** `2048 MB` | **CPU:** `2 Cores` | **Hard Disk:** `20 GB`
5. **Network Adapters (Very Important!):**
   * **Adapter 1 (WAN / Untrusted):** `Bridged Adapter` ya `NAT` (taaki internet access mile).
   * **Adapter 2 (LAN / Internal SOC):** `Internal Network` $\rightarrow$ Name: **`intnet_soc`** (Ye network VM 2 SIEM aur VM 3 Honeypot ko apas me connect karega!).

---

## 💿 Step 2: pfSense ISO Install Karna
1. pfSense Community Edition ISO (`pfsense.org/download`) ko boot karo.
2. Default installation follow karo aur reboot karo.
3. Console me **Option 2 (Set interface(s) IP address)** select karke LAN IP ko static set karo:
   * **LAN IP:** `192.168.10.1` | **Subnet Bit:** `24`

---

## 📤 Step 3: Humare Files ko VMBox me Kaise Load Karein? (3 Easy Methods)

### Method A: Web GUI se XML Restore (Sabse Aasan Method for `config.xml`)
1. Apne Windows Laptop ya LAN VM se browser open karo: `https://192.168.10.1`
2. Default Login: Username `admin`, Password `pfsense`
3. Go to **Diagnostics $\rightarrow$ Backup & Restore**.
4. **Restore Configuration** section me humari file upload karo:
   `C:\Users\gaura\OneDrive\Desktop\soc\vm1_firewall_edge\pfsense_config\config.xml`
5. **"Restore"** click karo! VM reboot hoga aur hamare **SOAR Blocklist Tables, Firewall Rules aur Syslog SIEM settings** automatically apply ho jayenge!

### Method B: SSH se Scripts & Rules Upload Karna (Command Line)
1. pfSense GUI me SSH enable karo: **System $\rightarrow$ Advanced $\rightarrow$ Enable Secure Shell**.
2. Apne Windows Laptop ke PowerShell se ye command chalao:
   ```powershell
   scp -r C:\Users\gaura\OneDrive\Desktop\soc\vm1_firewall_edge root@192.168.10.1:/root/soc_vm1/
   ```
3. pfSense VM me SSH login karke deploy script chala do:
   ```bash
   ssh root@192.168.10.1
   cd /root/soc_vm1/scripts/
   chmod +x deploy_pfsense_suricata.sh
   ./deploy_pfsense_suricata.sh
   ```

---

## 🤖 Step 4: One-Click Automated PowerShell Deployment (Optional)
Humne is folder me ek PowerShell script build kiya hai: **`deploy_to_vmbox.ps1`**.
Jaise hi aapka pfSense VMBox me boot hokar `192.168.10.1` par aayega, aap Windows PowerShell se bas ye command run kar dena:
```powershell
.\deploy_to_vmbox.ps1 -VM_IP "192.168.10.1" -Password "pfsense"
```
Ye script automatically sabhi rules, YAML aur bash scripts ko VM me push karke install kar dega!
