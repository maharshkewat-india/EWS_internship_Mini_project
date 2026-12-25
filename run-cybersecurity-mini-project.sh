#!/bin/bash

set -uo pipefail

if [[ "$(id -u)" -ne 0 ]]; then
    echo "Run this script after: sudo su"
    exit 1
fi

PROJECT_NAME="Cybersecurity-Mini-Project"
OUTPUT_DIR="$HOME/$PROJECT_NAME"
TARGET_FILE="$OUTPUT_DIR/target.txt"
RESULT_FILE="$OUTPUT_DIR/results-summary.txt"
LAB_SUBNET="192.168.164.0/24"
TARGET_IP="192.168.164.130"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

print_header() {
    printf '\n%b=== %s ===%b\n' "$GREEN" "$1" "$NC"
}

print_warning() {
    printf '%bWARNING:%b %s\n' "$YELLOW" "$NC" "$1"
}

require_command() {
    command -v "$1" >/dev/null 2>&1
}

capture_screenshot() {
    local output="$1"

    if require_command xfce4-screenshooter; then
        xfce4-screenshooter -f -s "$output" >/dev/null 2>&1
    elif require_command gnome-screenshot; then
        gnome-screenshot -f "$output" >/dev/null 2>&1
    elif require_command scrot; then
        scrot "$output" >/dev/null 2>&1
    elif require_command import; then
        import -window root "$output" >/dev/null 2>&1
    fi
}

save_output() {
    local label="$1"
    shift
    printf '\n--- %s ---\n' "$label" >> "$RESULT_FILE"
    "$@" >> "$RESULT_FILE" 2>&1
}

mkdir -p "$OUTPUT_DIR/screenshots" "$OUTPUT_DIR/passive-recon" "$OUTPUT_DIR/scans" "$OUTPUT_DIR/vulnerability-analysis"

printf 'Cybersecurity Mini Project - Automated Lab Assessment\n' > "$RESULT_FILE"
printf 'Run date: %s\n\n' "$(date)" >> "$RESULT_FILE"

print_header "Safety and Target Check"
cat <<'EOF'
This script performs non-exploit reconnaissance only.
It targets Metasploitable 2 at 192.168.164.130 in the VirtualBox 192.168.164.0/24 Host-only subnet.
No public IP, internet system, or exploit payload is targeted.
EOF

OWN_HOST_ONLY_IP=$(ip -4 addr show | awk '/192\.168\.164\.[0-9]+\/24/{print $2}' | cut -d/ -f1 | head -n1)
if [[ -z "$OWN_HOST_ONLY_IP" ]]; then
    print_warning "No 192.168.164.x Host-only interface was found. Configure VirtualBox Host-only networking first."
    exit 1
fi

HOST_DISCOVERY_TEMP="$OUTPUT_DIR/scans/host-discovery-auto.txt"
nmap -sn "$LAB_SUBNET" -oG "$HOST_DISCOVERY_TEMP" >/dev/null 2>&1

if ! awk '/Status: Up/{print $2}' "$HOST_DISCOVERY_TEMP" | grep -qxF "$TARGET_IP"; then
    print_warning "Metasploitable 2 was not detected at $TARGET_IP. Start the VM and verify Host-only networking."
    exit 1
fi

printf 'Own Kali IP: %s\n' "$OWN_HOST_ONLY_IP" > "$OUTPUT_DIR/scans/own-kali-ip.txt"

printf 'Target IP: %s\n' "$TARGET_IP" > "$TARGET_FILE"
printf 'Target IP: %s\n' "$TARGET_IP" >> "$RESULT_FILE"

print_header "Checking Kali Tools"
REQUIRED_TOOLS=(nmap whois dig nslookup nikto curl zip)
MISSING_TOOLS=()

for tool in "${REQUIRED_TOOLS[@]}"; do
    if ! require_command "$tool"; then
        MISSING_TOOLS+=("$tool")
    fi
done

if (( ${#MISSING_TOOLS[@]} > 0)); then
    print_warning "Installing missing tools automatically: ${MISSING_TOOLS[*]}"
    export DEBIAN_FRONTEND=noninteractive
    apt-get update
    apt-get install -y nmap whois dnsutils nikto curl zip exploitdb jq python3 imagemagick scrot xfce4-screenshooter gnome-screenshot
fi

print_header "Interfaces"
ip a | tee "$OUTPUT_DIR/scans/interfaces.txt"
ip -brief address > "$OUTPUT_DIR/scans/interfaces-brief.txt"
printf '\n--- Network interfaces ---\n' >> "$RESULT_FILE"
ip a >> "$RESULT_FILE" 2>&1
capture_screenshot "$OUTPUT_DIR/screenshots/S1-VM-setup.png"
capture_screenshot "$OUTPUT_DIR/screenshots/S2-Host-only-network.png"
capture_screenshot "$OUTPUT_DIR/screenshots/S3-Interfaces-and-target.png"

print_header "Passive Reconnaissance"

if require_command whois; then
    whois nmap.org > "$OUTPUT_DIR/passive-recon/nmap-org-whois.txt" 2>&1
fi

dig nmap.org A +short > "$OUTPUT_DIR/passive-recon/nmap-org-A.txt" 2>&1
dig nmap.org MX +short > "$OUTPUT_DIR/passive-recon/nmap-org-MX.txt" 2>&1
dig nmap.org NS +short > "$OUTPUT_DIR/passive-recon/nmap-org-NS.txt" 2>&1
dig nmap.org TXT +short > "$OUTPUT_DIR/passive-recon/nmap-org-TXT.txt" 2>&1
nslookup nmap.org > "$OUTPUT_DIR/passive-recon/nmap-org-nslookup.txt" 2>&1

if require_command curl; then
    curl -L --fail --silent --show-error "https://crt.sh/?q=%25.nmap.org&output=json" > "$OUTPUT_DIR/passive-recon/nmap-org-certificates.json" 2>&1 || true
    curl -L --fail --silent --show-error "https://nmap.org/sitemap.xml" > "$OUTPUT_DIR/passive-recon/nmap-org-sitemap.xml" 2>&1 || true
fi

python3 - "$OUTPUT_DIR/passive-recon/nmap-org-certificates.json" "$OUTPUT_DIR/passive-recon/nmap-org-subdomains.txt" <<'PYCODE'
import json
import sys

source, destination = sys.argv[1:]
subdomains = set()

try:
    with open(source, "r", encoding="utf-8") as handle:
        records = json.load(handle)
except (OSError, json.JSONDecodeError):
    records = []

for record in records:
    value = record.get("name_value", "")
    for name in str(value).splitlines():
        name = name.strip().lower().lstrip("*. ")
        if name.endswith("nmap.org") and name:
            subdomains.add(name)

with open(destination, "w", encoding="utf-8") as handle:
    for name in sorted(subdomains):
        handle.write(name + "\n")
PYCODE

cat > "$OUTPUT_DIR/passive-recon/nmap-org-subdomain-facts.txt" <<'EOF'
Nmap.org Subdomain and Certificate Facts

The subdomains are listed in nmap-org-subdomains.txt.
Review at least four subdomains and record:
1. Subdomain name
2. Whether it appears intended for public or internal use
3. What information a public attacker could learn
4. How certificate or DNS exposure could assist an attack
EOF

cat > "$OUTPUT_DIR/passive-recon/passive-recon-checklist.txt" <<'EOF'
Passive Reconnaissance Checklist

1. Open nmap-org-whois.txt and record:
   - Registrar name
   - Creation date
   - Expiry date
   - Name servers

2. Open nmap-org-A.txt, MX.txt, NS.txt, and TXT.txt.
   - A: IPv4 address
   - MX: Mail servers
   - NS: Authoritative name servers
   - TXT: Security and verification records

3. Open nmap-org-certificates.json.
   - Record at least four subdomains.
   - Explain how an attacker could misuse each fact.

4. In a browser, search: sitemap.org filetype:pdf
EOF

print_header "Host Discovery"
nmap -sn "$LAB_SUBNET" | tee "$OUTPUT_DIR/scans/host-discovery.txt"
nmap -sn "$LAB_SUBNET" -oG "$OUTPUT_DIR/scans/host-discovery.gnmap" >/dev/null

print_header "Quick Port Scan"
nmap -T4 -F "$TARGET_IP" -oN "$OUTPUT_DIR/scans/quick-scan.txt"
capture_screenshot "$OUTPUT_DIR/screenshots/S4-Quick-and-full-scan.png"

print_header "Full Port and Version Scan"
nmap -p- -sV "$TARGET_IP" -oN "$OUTPUT_DIR/scans/full-port-version-scan.txt"
capture_screenshot "$OUTPUT_DIR/screenshots/S4-Quick-and-full-scan.png"

print_header "Nmap Vulnerability Scripts"
nmap --script=vuln "$TARGET_IP" -oN "$OUTPUT_DIR/vulnerability-analysis/nmap-vuln.txt"
capture_screenshot "$OUTPUT_DIR/screenshots/S5-Vulnerability-evidence.png"

print_header "FTP Analysis"
nmap --script ftp-anon -p 21 "$TARGET_IP" -oN "$OUTPUT_DIR/vulnerability-analysis/ftp-anon.txt"
nmap --script ftp-vsftpd-backdoor -p 21 "$TARGET_IP" -oN "$OUTPUT_DIR/vulnerability-analysis/ftp-vsftpd-backdoor.txt"

print_header "Samba Analysis"
nmap --script smb-os-discovery -p 445 "$TARGET_IP" -oN "$OUTPUT_DIR/vulnerability-analysis/samba-os-discovery.txt"
nmap --script='smb-vuln*' -p 139,445 "$TARGET_IP" -oN "$OUTPUT_DIR/vulnerability-analysis/samba-vuln.txt"

print_header "Web Server Analysis"
if require_command nikto; then
    nikto -h "http://$TARGET_IP" -output "$OUTPUT_DIR/vulnerability-analysis/nikto-port-80.txt" || true
    nikto -h "http://$TARGET_IP:8080" -output "$OUTPUT_DIR/vulnerability-analysis/nikto-port-8080.txt" || true
fi
capture_screenshot "$OUTPUT_DIR/screenshots/S6-Nikto-web-evidence.png"

curl --max-time 10 -I "http://$TARGET_IP" > "$OUTPUT_DIR/vulnerability-analysis/web-port-80-headers.txt" 2>&1 || true
curl --max-time 10 -I "http://$TARGET_IP:8080" > "$OUTPUT_DIR/vulnerability-analysis/web-port-8080-headers.txt" 2>&1 || true

print_header "Known Exploit and CVE Reference Search"
if require_command searchsploit; then
    searchsploit VSFTPD 2.3.4 > "$OUTPUT_DIR/vulnerability-analysis/searchsploit-vsftpd.txt" 2>&1 || true
    searchsploit Samba 3.0.20 > "$OUTPUT_DIR/vulnerability-analysis/searchsploit-samba.txt" 2>&1 || true
    searchsploit Apache 2.2.8 > "$OUTPUT_DIR/vulnerability-analysis/searchsploit-apache.txt" 2>&1 || true
    searchsploit PHP 5.2.4 > "$OUTPUT_DIR/vulnerability-analysis/searchsploit-php.txt" 2>&1 || true
fi

print_header "CVE and CVSS Research"
: > "$OUTPUT_DIR/vulnerability-analysis/cve-cvss-results.txt"

CVE_IDS=(
    CVE-2011-2523
    CVE-2007-2447
    CVE-2011-3192
    CVE-2008-0599
)

for CVE_ID in "${CVE_IDS[@]}"; do
    CVE_JSON="$OUTPUT_DIR/vulnerability-analysis/${CVE_ID}.json"
    curl -L --fail --silent --show-error --max-time 30 \
        "https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=${CVE_ID}" \
        -o "$CVE_JSON" 2>/dev/null || true

    python3 - "$CVE_ID" "$CVE_JSON" "$OUTPUT_DIR/vulnerability-analysis/cve-cvss-results.txt" <<'PYCODE'
import json
import sys

cve_id, source, destination = sys.argv[1:]

try:
    with open(source, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    cve = data["vulnerabilities"][0]["cve"]
    descriptions = cve.get("descriptions", [])
    description = next((item["value"] for item in descriptions if item.get("lang") == "en"), "Description unavailable")

    metrics = cve.get("metrics", {})
    score = "Unavailable"
    severity = "Unavailable"
    vector = "Unavailable"

    for metric_name in ("cvssMetricV31", "cvssMetricV30", "cvssMetricV2"):
        entries = metrics.get(metric_name, [])
        if entries:
            cvss_data = entries[0].get("cvssData", {})
            score = str(cvss_data.get("baseScore", "Unavailable"))
            severity = str(cvss_data.get("baseSeverity", entries[0].get("baseSeverity", "Unavailable")))
            vector = str(cvss_data.get("vectorString", "Unavailable"))
            break

    line = f"{cve_id} | CVSS: {score} | Severity: {severity} | Vector: {vector}\n{description}\n"
except (OSError, json.JSONDecodeError, KeyError, IndexError, TypeError):
    line = f"{cve_id} | CVSS: unavailable | Verify on NVD or CISA KEV manually\n"

with open(destination, "a", encoding="utf-8") as handle:
    handle.write(line + "\n")
PYCODE
done

cat >> "$OUTPUT_DIR/vulnerability-analysis/cve-cvss-results.txt" <<'EOF'

Candidate CVEs for this lab:
- CVE-2011-2523 - old VSFTPD 2.3.4 backdoor.
- CVE-2007-2447 - possible Metasploitable Samba 3.0.20 issue.
- CVE-2011-3192 - Apache range header denial of service.
- CVE-2008-0599 - old PHP issue example.

Verify the exact service version before reporting CVSS and exploitation impact.
EOF

cat > "$OUTPUT_DIR/finding-template.txt" <<'EOF'
Finding 1

Title:
Affected system:
Port / service / version:
CVE:
CVSS version and score:
Evidence:
Impact:
Priority: Critical / High / Medium / Low
Fix:

Finding 2

Title:
Affected system:
Port / service / version:
CVE:
CVSS version and score:
Evidence:
Impact:
Priority: Critical / High / Medium / Low
Fix:

Finding 3

Title:
Affected system:
Port / service / version:
CVE:
CVSS version and score:
Evidence:
Impact:
Priority: Critical / High / Medium / Low
Fix:

Finding 4

Title:
Affected system:
Port / service / version:
CVE:
CVSS version and score:
Evidence:
Impact:
Priority: Critical / High / Medium / Low
Fix:

Finding 5

Title:
Affected system:
Port / service / version:
CVE:
CVSS version and score:
Evidence:
Impact:
Priority: Critical / High / Medium / Low
Fix:
EOF

cat > "$OUTPUT_DIR/report-checklist.txt" <<'EOF'
Report Checklist - 5 to 8 Pages

1. Cover page: title, name, batch, date
2. Executive summary: 5 to 8 lines in plain English
3. Scope and rules of engagement
4. Method and tools used
5. Passive reconnaissance findings
6. Open ports and services table
7. At least five findings
8. Prioritized fixes
9. Conclusion

Submission ZIP

YourName_MiniProject.zip
- Report.pdf
- Screenshots S1.png to S6.png
- This Cybersecurity-Mini-Project folder

Example ZIP command:
cd ~
zip -r YourName_MiniProject.zip Cybersecurity-Mini-Project
EOF

cat > "$OUTPUT_DIR/viva-preparation.txt" <<'EOF'
Viva Questions

1. What is the difference between passive and active reconnaissance?
2. What is the difference between vulnerability, threat, and risk?
3. Why did the all-port scan show more ports than the quick scan?
4. What does -sV do and why does it matter?
5. What is a false negative? Give an example from this project.
6. Which finding would you fix first and why?
EOF

print_header "Evidence Capture Complete"

cat > "$OUTPUT_DIR/screenshots/SCREENSHOT-EVIDENCE-NAMES.txt" <<EOF
S1-VM-setup.png
S2-Host-only-network.png
S3-Interfaces-and-target.png
S4-Quick-and-full-scan.png
S5-Vulnerability-evidence.png
S6-Nikto-web-evidence.png

Rename these files to S1.png through S6.png in the submission if required.
EOF

print_warning "Full-desktop evidence names are automated. Keep the relevant terminal output visible during the run for readable screenshots."

print_header "Completed"
printf '\nAssessment files: %s\n' "$OUTPUT_DIR"
printf 'Review these files first:\n'
printf '  - %s/scans/full-port-version-scan.txt\n' "$OUTPUT_DIR"
printf '  - %s/vulnerability-analysis/nmap-vuln.txt\n' "$OUTPUT_DIR"
printf '  - %s/vulnerability-analysis/nikto-port-80.txt\n' "$OUTPUT_DIR"
printf '  - %s/finding-template.txt\n' "$OUTPUT_DIR"
printf '  - %s/report-checklist.txt\n' "$OUTPUT_DIR"

STUDENT_NAME="MAHARSH EWS"
cd "$HOME" || exit 1
zip -r "${STUDENT_NAME}_MiniProject.zip" "$PROJECT_NAME" >/dev/null
printf 'Created: %s/%s_MiniProject.zip\n' "$HOME" "$STUDENT_NAME"
