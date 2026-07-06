# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — VIRTUALBOX AUTOMATED PROVISIONER
# ==============================================================================
# File: vm1_firewall_edge/deploy_to_vmbox.ps1
# Description: Automates uploading config.xml, suricata rules, and setup scripts
#              from the Windows Host Laptop directly into VM 1 (VirtualBox).
# ==============================================================================

param(
    [string]$VM_IP = "192.168.10.1",
    [string]$Username = "root",
    [string]$Password = "pfsense"
)

Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host " [!] ENTERPRISE SOC: DEPLOYING VM 1 FILES TO VIRTUALBOX ($VM_IP)" -ForegroundColor Yellow
Write-Host "========================================================================" -ForegroundColor Cyan

$LocalDir = "C:\Users\gaura\OneDrive\Desktop\soc\vm1_firewall_edge"

Write-Host " [*] Checking network reachability to VM 1 ($VM_IP)..." -ForegroundColor DarkGray
$Ping = Test-Connection -ComputerName $VM_IP -Count 1 -Quiet
if (-not $Ping) {
    Write-Host " [!] WARNING: VM 1 ($VM_IP) is not responding to ping. Ensure VirtualBox network adapter is connected to intnet_soc or bridged." -ForegroundColor Red
} else {
    Write-Host " [+] VM 1 is online and reachable!" -ForegroundColor Green
}

Write-Host " [*] Uploading repository files via SCP to $Username@$VM_IP:/root/soc_vm1/..." -ForegroundColor Yellow
Write-Host "     (If prompted, accept SSH host key or enter password: $Password)" -ForegroundColor DarkGray

# Using OpenSSH scp built into Windows 10/11
$ScpCommand = "scp -o StrictHostKeyChecking=no -r `"$LocalDir`" ${Username}@${VM_IP}:/root/soc_vm1"
Write-Host " [*] Executing: $ScpCommand" -ForegroundColor DarkCyan

try {
    Invoke-Expression $ScpCommand
    Write-Host " [+] Files successfully transferred to VirtualBox VM 1!" -ForegroundColor Green
    
    Write-Host " [*] Executing automated FreeBSD provisioning script inside VM 1..." -ForegroundColor Yellow
    $SshCommand = "ssh -o StrictHostKeyChecking=no ${Username}@${VM_IP} `"cd /root/soc_vm1/vm1_firewall_edge/scripts/ && chmod +x deploy_pfsense_suricata.sh && ./deploy_pfsense_suricata.sh`""
    Invoke-Expression $SshCommand
    
    Write-Host "========================================================================" -ForegroundColor Cyan
    Write-Host " [+] SUCCESS! VM 1 PFSENSE & SURICATA EDGE IS ACTIVE & CONFIGURED!" -ForegroundColor Green
    Write-Host "========================================================================" -ForegroundColor Cyan
} catch {
    Write-Host " [-] Error deploying via SSH/SCP: $_" -ForegroundColor Red
    Write-Host " [*] TIP: You can also manually upload config.xml via the pfSense Web GUI (https://$VM_IP -> Diagnostics -> Backup & Restore)." -ForegroundColor Yellow
}
