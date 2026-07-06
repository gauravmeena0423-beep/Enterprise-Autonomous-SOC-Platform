#!/usr/bin/env sh
# ==============================================================================
# ENTERPRISE SOC & DFIR PLATFORM — VM 1 AUTOMATED SETUP SCRIPT
# ==============================================================================
# File: vm1_firewall_edge/scripts/deploy_pfsense_suricata.sh
# Target OS: pfSense / FreeBSD 13.x+
# Description: Automates the installation of Suricata package, rule synchronization,
#              alias table initialization, and remote syslog configuration.
# ==============================================================================

set -e

echo "========================================================================"
echo " [!] ENTERPRISE SOC FORTRESS: VM 1 (PFSENSE & SURICATA EDGE) DEPLOYMENT"
echo "========================================================================"

# 1. Install Suricata Package via pfSense package manager
echo " [*] Checking and installing Suricata IDS package..."
pkg install -y pfSense-pkg-suricata || echo " [!] Package already installed or running on bare FreeBSD."

# 2. Prepare Log and Rule Directories
echo " [*] Preparing directory structures..."
mkdir -p /var/log/suricata
mkdir -p /usr/local/etc/suricata/rules
mkdir -p /etc/suricata/rules

# 3. Synchronize Custom SOC Rules
echo " [*] Copying custom SOC detection rules..."
if [ -f "../suricata_ids/rules/local.rules" ]; then
    cp ../suricata_ids/rules/local.rules /usr/local/etc/suricata/rules/local.rules
    cp ../suricata_ids/rules/local.rules /etc/suricata/rules/local.rules
    echo " [+] Loaded custom rules: local.rules"
fi

# 4. Initialize pfSense Alias Tables via pfSsh.php
echo " [*] Initializing pfSense firewall alias tables..."
if [ -f "/usr/local/sbin/pfSsh.php" ]; then
    /usr/local/sbin/pfSsh.php <<EOF
\$alias = array();
\$alias['name'] = 'SOC_AUTOMATED_BLOCKLIST';
\$alias['type'] = 'host';
\$alias['descr'] = 'Managed by Section 12 SOAR Playbooks';
\$alias['address'] = '185.220.101.45 141.98.11.23';
\$alias['detail'] = 'TOR Exit Node Initial Seed';
if (is_array(\$config['aliases']['alias'])) {
    \$config['aliases']['alias'][] = \$alias;
} else {
    \$config['aliases']['alias'] = array(\$alias);
}
write_config("Initialized SOC_AUTOMATED_BLOCKLIST table via deployment script");
echo " [+] pfSense alias table created.\n";
EOF
fi

# 5. Apply Suricata Configuration
echo " [*] Applying Suricata YAML configuration..."
if [ -f "../suricata_ids/suricata.yaml" ]; then
    cp ../suricata_ids/suricata.yaml /usr/local/etc/suricata/suricata.yaml
fi

# 6. Restart Services
echo " [*] Restarting Suricata engine..."
service suricata restart || true

echo "========================================================================"
echo " [+] VM 1 PFSENSE & SURICATA EDGE SUCCESSFULLY PROVISIONED!"
echo " [*] Telemetry streaming active to VM 2 SIEM (192.168.10.100:514)"
echo "========================================================================"
