# EWB Cybersecurity Mini Project - Tasks and Procedure

## Kali One-Command Automation

Copy the script into Kali, then use only `sudo su` and run it:

```bash
sudo su
cd ~
chmod +x run-cybersecurity-mini-project.sh
./run-cybersecurity-mini-project.sh
```

The script is configured for the Metasploitable 2 Host-only IP `192.168.164.130`. It validates that the target is visible on `192.168.164.0/24`, automatically installs missing tools, performs all scans, extracts certificate subdomains, fetches candidate CVE details and CVSS scores from NVD, captures desktop evidence where Kali has a screenshot tool, creates report templates under `~/Cybersecurity-Mini-Project`, and creates `Student_MiniProject.zip`. No script prompt is required.

## Project Goal

Assess a deliberately vulnerable Metasploitable 2 target inside an isolated virtual lab, identify security weaknesses, verify findings, prioritize fixes, and submit a concise security assessment report.

## Rules to Follow

- Scan and test only your own Metasploitable 2 virtual machine.
- Do not scan or attack systems on the internet.
- Do not attack college Wi-Fi, home routers, or third-party devices.
- Use Host-only networking or a private lab network.
- Never use a bridged or NAT network for the vulnerable machine.
- Do not run harmful exploit payloads or intentionally break into real systems.
- Metasploitable 2 is intentionally vulnerable and must never be placed on an external network.

## 1. Lab Setup

### Required software

- Laptop: at least 8 GB RAM and about 40 GB free disk space
- VirtualBox
- Kali Linux virtual machine
- Metasploitable 2 target virtual machine

### Create the target

1. Extract the Metasploitable 2 ZIP file.
2. In VirtualBox, use **New**, name the machine `Metasploitable2`, set **Linux** and **Ubuntu (32-bit)**, and allocate 1024 MB RAM.
3. Use an existing virtual hard disk file and select the extracted `Metasploitable.vmdk` file.
4. Start the target.
5. Log in with username `msfadmin` and password `msfadmin` if console access is required.

### Configure the host-only network

1. In VirtualBox, open **File > Tools > Network Manager > Host-only Networks**.
2. Configure an empty host-only network.
3. Enable the DHCP server.
4. Attach both virtual machines to the Host-only Adapter.
5. Start both VMs.
6. Take a screenshot of an interface showing the host-only IP address. For this lab setup, Metasploitable 2 is `192.168.164.130` and the Host-only subnet is `192.168.164.0/24`.

The table below shows the adapter setup:

| VM | Adapter 1 | Adapter 2 |
|---|---|---|
| Metasploitable2 | Host-only Adapter | Disabled |
| Kali / Parrot | Host-only Adapter | NAT for internet only |

## 2. Passive Reconnaissance

### Task 2.1: Find the domain owner

On Kali Linux:

```bash
whois nmap.org | tee nmap.txt
```

Review and record:

- Registrar name
- Creation date
- Expiry date
- Name servers

Only read public records. Do not attack `nmap.org` or any other website.

### Task 2.2: Collect DNS records

Use public DNS lookups such as:

```bash
dig nmap.org A +short
dig nmap.org MX +short
dig nmap.org NS +short
dig nmap.org TXT +short
nslookup nmap.org
```

Record:

| Record | Meaning |
|---|---|
| A | IPv4 address of the domain |
| MX | Mail servers |
| NS | Authoritative name servers |
| TXT | Text records, often used for security or verification settings |

### Task 2.3: Search engine and certificate information

1. Search for `sitemap.org filetype:pdf` in a browser.
2. Open `crt.sh` and search for `nmap.org`.
3. Review subdomains shown in certificates.
4. Record at least four facts about the attack surface and how an attacker could misuse each fact.
5. Save a screenshot if required for evidence.

## 3. Host Discovery and Scanning

### Task 3.1: Find the target IP address

Run Kali commands such as:

```bash
sudo -s
ip a
```

Look for the host-only interface and IP address. Do not run scans against any system outside your lab.

### Task 3.2: Discover live hosts

```bash
nmap -sn 192.168.164.0/24
```

Record:

- Live IP addresses
- The Metasploitable 2 host IP
- Your Kali host IP

### Task 3.3: Quick scan

```bash
nmap -T4 -F 192.168.164.130
```

Purpose: identify the most common open ports and services quickly.

### Task 3.4: Full port scan

```bash
nmap -p- -sV 192.168.164.130
```

Purpose: scan all TCP ports and identify service versions.

### Task 3.5: Vulnerability scripts

```bash
nmap --script=vuln 192.168.164.130
```

Review the output and compare it with service versions. Do not assume that every script result is a real vulnerability.

## 4. Vulnerability Analysis

### Task 4.1: FTP

Run:

```bash
nmap --script ftp-anon -p 21 192.168.164.130
nmap --script ftp-vsftpd-backdoor -p 21 192.168.164.130
```

The expected finding is a vulnerability related to an old FTP server, commonly reported as VSFTPD 2.3.4 with CVE-2011-2523.

### Task 4.2: Samba

Run:

```bash
nmap --script smb-os-discovery -p 445 192.168.164.130
sudo nmap --script='smb-vuln*' -p 139,445 192.168.164.130
```

The first command can show Samba 3.0.20-Debian. The second command should be reviewed carefully.

Important: a negative Samba/Nmap result does not prove that the service is safe. Verify findings with service versions, other tools, and CVE information.

### Task 4.3: Web server

Run:

```bash
nikto -h http://192.168.164.130
nikto -h http://192.168.164.130:8080
```

Review Apache and PHP versions, dangerous web paths, directory exposure, and outdated components. Pick at least two relevant findings for the report and capture screenshots.

### Task 4.4: Research known vulnerabilities

For each useful tool result:

1. Read the exact service name and version.
2. Search for the CVE ID or vendor advisory.
3. Record the CVSS score from an authoritative source.
4. Record the CVSS version, affected system, impact, and fix.
5. Do not execute the exploit.

Useful target examples include:

- VSFTPD 2.3.4 / CVE-2011-2523
- Samba-related CVEs
- Apache 2.2.8 and PHP 5.2.4 / related vulnerabilities
- WebDAV or outdated web components

Use `searchsploit` or vendor/NVD information for research, but do not run exploits against systems outside the lab.

## 5. Challenge and Risk Rating

Create at least five findings. For each finding, complete:

| Field | Information |
|---|---|
| Title | Name of the weakness |
| Affected system | Target IP, port, and service |
| CVE / CVSS | Known vulnerability ID and score |
| Evidence | Screenshot, command output, or version evidence |
| Impact | What an attacker could do |
| Fix | Specific configuration or update action |

Prioritize findings as Critical, High, Medium, or Low using evidence and potential impact.

Example finding format:

| Field | Value |
|---|---|
| Title | VSFTPD 2.3.4 backdoor |
| Affected | Target server port 21/tcp |
| CVE / CVSS | CVE-2011-2523, 9.8 Critical where applicable |
| Evidence | Screenshot S5; FTP version output |
| Impact | Possible unauthorized remote command execution |
| Fix | Remove or replace VSFTPD 2.3.4; install a supported FTP server or disable port 21 |

## 6. Report and Submission

### Report length

Create a 5 to 8 page PDF report.

### Required report sections

1. Cover page with project title, name, batch, and date
2. Executive summary in plain English for managers
3. Scope and rules of engagement
4. Method and tools used
5. Passive reconnaissance findings
6. Open ports and services table
7. At least five findings
8. Prioritized remediation list
9. Conclusion and lessons learned

### Submission files

Submit one ZIP file named:

```text
YourName_MiniProject.zip
```

The ZIP must contain:

- `Report.pdf`
- Screenshots `S1.png` to `S6.png`
- All text or command output files from the mini-project folder
- Evidence that the tested target was `192.168.164.130`

Example:

```bash
cd ~
zip -r YourName_MiniProject.zip mini-project
```

## 7. Evidence Screenshots

Capture evidence for:

- S1: Student or VM setup context
- S2: Host-only network or VM network settings
- S3: Target IP address or interface
- S4: Port or service scan result
- S5: One vulnerability finding with version evidence
- S6: One web or Nikto finding

Every screenshot should be readable and clearly show the relevant command or result.

## 8. Viva Preparation

Prepare answers for:

1. What is the difference between passive and active reconnaissance?
2. What is the difference between a vulnerability, threat, and risk?
3. Why did the all-port scan show more ports than the quick scan?
4. What does `-sV` do and why does it matter?
5. What is a false negative? Give an example from this project.
6. Which finding would you fix first and why?

## 9. Cleanup

After evidence and the report are complete:

1. Copy the project ZIP file to an external folder or USB drive.
2. Shut down Metasploitable 2 using `sudo shutdown -h now`.
3. Shut down Kali Linux.
4. Keep Metasploitable 2 in Host-only mode only. Never bridge or expose it to an external network.

## 10. Marking Areas

| Area | Marks |
|---|---:|
| Lab setup and safety rules | 10 |
| Passive reconnaissance | 10 |
| Host discovery and scanning | 20 |
| Vulnerability analysis | 25 |
| Challenge tasks | 15 |
| Report quality and fixes | 10 |
| Viva / oral questions | 10 |
| Total | 100 |
