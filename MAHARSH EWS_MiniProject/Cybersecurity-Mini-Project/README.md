# Cybersecurity Mini Project - Evidence and Completeness Analysis

## Project Status

**Overall status:** Evidence-backed analysis, corrected findings, real nmap.org browser screenshot, report, and submission ZIP are complete.

- Target: Metasploitable 2 - `192.168.164.130`
- Lab network: VirtualBox Host-only - `192.168.164.0/24`
- Kali interface: `192.168.164.131`
- Assessment date: `25 December 2026`
- Quick scan: 18 open TCP ports
- Full TCP scan: 30 open TCP ports
- Screen evidence: 6 valid PNG files
- Existing report: [EWB_Cybersecurity_MiniProject_Report.pdf](../../EWB_Cybersecurity_MiniProject_Report.pdf)
- Existing submission ZIP: [MAHARSH EWS_MiniProject.zip](../../MAHARSH%20EWS_MiniProject.zip)

The report and automation script should be corrected before final submission. Raw scan evidence is more reliable than any auto-generated summary that extends or changes the recorded results.

## Required Deliverables

| Deliverable | Status | Evidence |
|---|---|---|
| Target and lab configuration | Complete | `target.txt`, `scans/interfaces.txt`, `scans/own-kali-ip.txt` |
| Host discovery | Complete | `scans/host-discovery.txt`, `scans/host-discovery.gnmap` |
| Quick scan | Complete | `scans/quick-scan.txt` |
| Full port and service scan | Complete | `scans/full-port-version-scan.txt` |
| Passive WHOIS and DNS records | Complete | `passive-recon/nmap-org-whois.txt`, A/MX/NS/TXT and nslookup files |
| Certificate subdomain analysis | Complete | 88 JSON records returned successfully; five unique subdomains extracted |
| Search and certificate evidence | Complete | Real site:nmap.org filetype:pdf browser screenshot saved as screenshots/S2.png; crt.sh subdomains also recorded |
| Vulnerability scan | Complete | `vulnerability-analysis/nmap-vuln.txt` |
| FTP analysis | Complete | `ftp-anon.txt`, `ftp-vsftpd-backdoor.txt` |
| Samba analysis | Complete as a scan | `samba-os-discovery.txt`, `samba-vuln.txt` |
| Web analysis | Complete | Nikto and header files for port 80 |
| CVE and CVSS data | Complete, with corrections needed | `vulnerability-analysis/cve-cvss-results.txt` |
| Six screenshots | Present | `screenshots/S1-...png` through `S6-...png` |
| Completed finding template | Complete | `finding-template.txt` contains six evidence-linked findings |
| Report PDF | Present; regenerate after final corrections | `EWB_Cybersecurity_MiniProject_Report.pdf` |
| Submission ZIP | Present; rebuild required | Existing ZIP must be replaced with the corrected PDF and S1-S6 screenshots |

## Evidence Summary

### Lab and network

- Host discovery found live hosts at `192.168.164.1`, `192.168.164.2`, `192.168.164.130`, `192.168.164.254`, and `192.168.164.131`.
- The assessment target is confirmed as `192.168.164.130`.
- Kali is confirmed on `192.168.164.131/24`.
- The quick scan found 18 open TCP ports.
- The full scan found 30 open TCP ports and exact service versions.

### Passive reconnaissance

- Registrar: Dynadot Inc.
- Creation date: `18 January 1999`
- Expiry date: `18 January 2032`
- Name servers: `ns1.linode.com` through `ns5.linode.com`
- IPv4 address: `50.116.1.184`
- MX servers: Google Mail hosts
- TXT records: SPF and Google site verification records

The WHOIS and DNS evidence is complete. Certificate evidence is now complete: `nmap-org-certificates.json` contains 88 successful JSON records, and `nmap-org-subdomains.txt` contains five verified names: `nmap.org`, `www.nmap.org`, `issues.nmap.org`, `svn.nmap.org`, and `www.svn.nmap.org`.

## Supported Security Findings

These findings are directly supported or strongly linked by the saved evidence:

| Finding | Affected service | Evidence | Evidence-backed CVSS | Assessment |
|---|---|---|---|---|
| VSFTPD backdoor | `192.168.164.130:21/tcp` | `ftp-vsftpd-backdoor.txt` shows `uid=0(root)` | CVE-2011-2523: 9.8 Critical, CVSS 3.1 | Confirmed critical risk |
| Samba legacy command execution risk | `139,445/tcp` | `samba-os-discovery.txt` and `searchsploit-samba.txt` | CVE-2007-2447: 6.0 Medium, CVSS 2.0 | High-risk version context, but exploitation was not operationally verified |
| Root bind shell | `1524/tcp` | Full scan labels it `Metasploitable root shell` | No CVE confirmed | Critical design risk; connection evidence is missing |
| Trojaned UnrealIRCd | `6667/tcp`, `6697/tcp` | `nmap-vuln.txt` identifies a trojaned UnrealIRCd | No specific CVE confirmed | Critical risk; package integrity and backdoor behavior should be confirmed |
| Cleartext Telnet | `23/tcp` | Full scan identifies Linux telnetd | No CVE required | High risk |
| Legacy web stack | `80/tcp` | Apache 2.2.8, PHP 5.2.4, Nikto findings | CVE-2011-3192: 7.8 High, CVSS 2.0; PHP CVE-2008-0599: 9.8 Critical | High or critical depending on exact exposure and configuration |

Additional scan evidence exists for an outdated MySQL database, exposed rsh/rlogin/X11/NFS/RMI/DRb services, VNC, X11, Tomcat, and weak web cookie/header settings. These should only be reported with evidence-specific impact and not with self-assigned CVSS scores unless a supporting CVE is verified.

## CVSS and Report Corrections

The report generator has been aligned with the saved evidence:

1. Samba CVE-2007-2447 is `6.0 Medium` on the recorded CVSS 2.0 result.
2. Apache CVE-2011-3192 is `7.8 High` on the recorded CVSS 2.0 result.
3. PHP CVE-2008-0599 is `9.8 Critical` for PHP before 5.2.6, but exploitation remains configuration-dependent.
4. The NFS finding is limited to unverified export exposure because read/write access was not tested.
5. Port 1524 is described as a likely critical bind-shell exposure, with live connection confirmation still recommended.
6. UnrealIRCd has no specific CVE assigned in this project evidence.
7. The actual batch value is `Batch 4`.
8. Certificate subdomains now come from 88 successful JSON records.

## Remaining Items

- No action required for the site:nmap.org filetype:pdf browser search; the real screenshot is saved as S2.png.
- Optionally verify NFS exports and port 1524 with live, authorized lab commands.

## Completed Submission Fixes

- Batch updated to `Batch 4`.
- Certificate subdomains verified and recorded.
- Finding template completed with six findings.
- Screenshot names normalized to `S1.png` through `S6.png`.
- Report PDF rebuilt and included in the project package.
- Submission ZIP rebuilt with the full project evidence folder.

## Open-Ports Summary

| Port | Service/version | Assessment |
|---|---|---|
| 21 | VSFTPD 2.3.4 | Confirmed backdoor finding |
| 22 | OpenSSH 4.7p1 Debian | Legacy, patch and authentication review |
| 23 | Linux telnetd | Cleartext administrative protocol |
| 25 | Postfix | TLS and relay configuration review |
| 53 | ISC BIND 9.4.2 | Legacy DNS service |
| 80 | Apache 2.2.8, PHP 5.2.4 | Legacy web stack and unsafe exposure |
| 139, 445 | Samba 3.0.20-Debian context | Legacy file-sharing service |
| 1524 | Metasploitable root bind shell | Critical exposure |
| 2049 | NFS 2-4 | Exports need verification |
| 2121 | ProFTPD 1.3.1 | Legacy FTP service |
| 3306 | MySQL 5.0.51a | Database should not be publicly reachable |
| 5900 | VNC 3.3 | Remote GUI exposure |
| 6667, 6697 | UnrealIRCd | Possible trojaned IRC service |
| 8180 | Apache Tomcat/Coyote 1.1 | Legacy application server; 8080 did not respond |

## Prioritized Remediation

1. Keep the Metasploitable host isolated on Host-only networking and do not expose it externally.
2. Retire or rebuild the host immediately. It contains multiple direct compromise paths.
3. Remove or replace VSFTPD 2.3.4 and block port 21 or restrict it to SFTP.
4. Remove the port 1524 bind-shell service and block it at the host firewall.
5. Remove or rebuild the trojaned UnrealIRCd installation.
6. Disable Telnet and legacy rsh/rlogin services; use SSH with key-based authentication.
7. Upgrade or replace Samba and restrict SMB shares to approved hosts and least-privilege identities.
8. Verify NFS exports and disable NFS if unused.
9. Replace Apache/PHP, remove phpinfo, disable TRACE/WebDAV, harden headers, and add modern TLS.
10. Restrict database, VNC, X11, RMI, DRb, and Tomcat services to administrative networks.

## Submission Checklist

- [x] Enter Batch 4 in the report
- [x] Correct the report CVSS values
- [x] Verify certificate subdomains and record misuse implications
- [x] Complete at least five finding records
- [ ] Verify NFS export and bind-shell evidence
- [x] Rename screenshots to S1.png through S6.png
- [ ] Recapture S3 and S4 as separate quick/full or FTP-Samba guide evidence if strict screenshot order is required
- [x] Place `Report.pdf` in the final project package
- [ ] Copy the complete `Cybersecurity-Mini-Project` folder
- [x] Rebuild `MAHARSH EWS_MiniProject.zip`
- [x] Prepare detailed viva answers and quick revision notes
- [ ] Shut down the vulnerable VM after evidence is retained

## Project Files

- `Cybersecurity-Mini-Project-Tasks.md` - original lab procedure
- `generate_cybersecurity_report.py` - ReportLab PDF generator
- `run-cybersecurity-mini-project.sh` - Kali automation script
- `MAHARSH EWS_MiniProject/Cybersecurity-Mini-Project/` - project evidence folder
- `EWB_Cybersecurity_MiniProject_Report.pdf` - generated report artifact
- `MAHARSH EWS_MiniProject.zip` - existing submission archive

## Safe Lab Usage

Only the private Metasploitable 2 host was assessed. The project should remain on VirtualBox Host-only networking and must not be placed on bridged or external networks. Do not execute the exploit payloads or harmful actions described in public CVE references against any real system.
