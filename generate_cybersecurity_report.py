from datetime import date
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether

OUTPUT = r"e:\Mini Project For EWS\EWB_Cybersecurity_MiniProject_Report.pdf"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=25, leading=30, alignment=TA_CENTER, textColor=colors.HexColor("#183153"), spaceAfter=16))
styles.add(ParagraphStyle(name="CoverSub", parent=styles["Normal"], fontName="Helvetica", fontSize=11, leading=15, alignment=TA_CENTER, textColor=colors.HexColor("#40516b")))
styles.add(ParagraphStyle(name="H1x", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=colors.HexColor("#183153"), spaceBefore=4, spaceAfter=10))
styles.add(ParagraphStyle(name="H2x", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=colors.HexColor("#1f6f78"), spaceBefore=8, spaceAfter=5))
styles.add(ParagraphStyle(name="Bodyx", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.2, leading=13, textColor=colors.HexColor("#263238"), spaceAfter=5))
styles.add(ParagraphStyle(name="Smallx", parent=styles["BodyText"], fontName="Helvetica", fontSize=8, leading=10.5, textColor=colors.HexColor("#263238")))
styles.add(ParagraphStyle(name="FindingTitle", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=10.5, leading=13, textColor=colors.HexColor("#183153"), spaceBefore=4, spaceAfter=4))


def P(text, style="Bodyx"):
    return Paragraph(text, styles[style])


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#d9e2ec"))
    canvas.line(doc.leftMargin, 0.55 * inch, doc.width + doc.leftMargin, 0.55 * inch)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#64748b"))
    canvas.drawString(doc.leftMargin, 0.35 * inch, "EWB Cybersecurity Mini Project - Metasploitable 2")
    canvas.drawRightString(doc.width + doc.leftMargin, 0.35 * inch, f"Page {doc.page}")
    canvas.restoreState()


doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    rightMargin=0.55 * inch,
    leftMargin=0.55 * inch,
    topMargin=0.58 * inch,
    bottomMargin=0.65 * inch,
    title="Cybersecurity Mini Project - Security Assessment",
    author="MAHARSH KEWAT",
)

story = []

# Page 1 - Cover
story.append(Spacer(1, 0.8 * inch))
story.append(P("CYBERSECURITY MINI PROJECT", "CoverSub"))
story.append(Spacer(1, 0.2 * inch))
story.append(P("Security Assessment Report", "CoverTitle"))
story.append(P("Metasploitable 2 - Reconnaissance, Scanning and Vulnerability Analysis", "CoverSub"))
story.append(Spacer(1, 0.45 * inch))
cover_table = Table([
    [P("<b>Student name</b>", "Bodyx"), P("MAHARSH KEWAT", "Bodyx")],
    [P("<b>Batch</b>", "Bodyx"), P("Batch 4", "Bodyx")],
    [P("<b>Submission date</b>", "Bodyx"), P("25 December 2026", "Bodyx")],
    [P("<b>Target</b>", "Bodyx"), P("Metasploitable 2 - 192.168.164.130", "Bodyx")],
    [P("<b>Lab network</b>", "Bodyx"), P("VirtualBox Host-only - 192.168.164.0/24", "Bodyx")],
], colWidths=[1.6 * inch, 4.5 * inch])
cover_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#edf4f7")),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ("TOPPADDING", (0, 0), (-1, -1), 7),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
]))
story.append(cover_table)
story.append(Spacer(1, 0.5 * inch))
story.append(P("Authorized isolated lab assessment", "CoverSub"))
story.append(PageBreak())

# Page 2 - Executive Summary
story.append(P("1. Executive Summary", "H1x"))
story.append(P("This assessment was performed only against the intentionally vulnerable Metasploitable 2 virtual machine at <b>192.168.164.130</b>. The Kali workstation was on the VirtualBox Host-only network <b>192.168.164.0/24</b>. The purpose was to identify exposed services, compare service versions with known weaknesses, collect evidence, and prioritize fixes. No public system, college network, or real production service was targeted."))
story.append(P("The assessment found a large attack surface: 18 common TCP ports were open in the quick scan, and the full scan identified 30 open TCP ports. The highest-risk findings were a backdoor in VSFTPD 2.3.4, a remotely accessible bind shell on port 1524, a trojaned UnrealIRCd service on port 6667, and a well-known command-execution vulnerability in Samba 3.0.20-Debian. Cleartext services, exposed file-sharing services, outdated web components, and weak TLS configurations increased the risk."))
summary_data = [[P("Overall risk", "Smallx"), P("<b>CRITICAL</b>", "Smallx")], [P("Critical findings", "Smallx"), P("VSFTPD backdoor; bind shell; IRC backdoor", "Smallx")], [P("Immediate actions", "Smallx"), P("Isolate or retire the host; remove ports 21, 1524 and 6667; replace or patch FTP, Samba and IRC", "Smallx")], [P("Business impact", "Smallx"), P("Possible unauthorized remote command execution, data access and denial of service", "Smallx")]]
t = Table(summary_data, colWidths=[1.45 * inch, 5.0 * inch])
t.setStyle(TableStyle([("BACKGROUND", (0,0), (0,-1), colors.HexColor("#edf4f7")), ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")), ("VALIGN", (0,0), (-1,-1), "TOP"), ("LEFTPADDING", (0,0), (-1,-1), 7), ("RIGHTPADDING", (0,0), (-1,-1), 7), ("TOPPADDING", (0,0), (-1,-1), 6), ("BOTTOMPADDING", (0,0), (-1,-1), 6)]))
story.append(t)
story.append(P("In a production environment, this host would require emergency containment and replacement rather than incremental hardening, because the confirmed configuration includes multiple direct remote-access paths and legacy software."))
story.append(PageBreak())

# Page 3 - Scope, rules and method
story.append(P("2. Scope, Rules and Method", "H1x"))
story.append(P("<b>In scope:</b> Metasploitable 2 at 192.168.164.130, private Host-only subnet 192.168.164.0/24, passive public-domain research, host discovery, port/service enumeration, safe Nmap NSE checks, Nikto web review, and CVE/CVSS research."))
story.append(P("<b>Out of scope:</b> Internet targets, college/home networks, password guessing, harmful exploit payloads, and actions intended to damage or persist on the target. This project used vulnerability analysis only; no operational exploit was run by the user."))
story.append(P("Tools and activity:", "H2x"))
method = Table([
    [P("Phase", "Smallx"), P("Tool / command", "Smallx"), P("Purpose", "Smallx")],
    [P("Passive recon", "Smallx"), P("whois, dig, nslookup, crt.sh", "Smallx"), P("Public ownership, DNS and certificate information", "Smallx")],
    [P("Host discovery", "Smallx"), P("nmap -sn 192.168.164.0/24", "Smallx"), P("Identify live hosts", "Smallx")],
    [P("Port scanning", "Smallx"), P("nmap -T4 -F; nmap -p- -sV", "Smallx"), P("Quick and complete TCP exposure", "Smallx")],
    [P("Vulnerability checks", "Smallx"), P("nmap --script=vuln; FTP/Samba scripts", "Smallx"), P("Check service-specific clues", "Smallx")],
    [P("Web review", "Smallx"), P("Nikto, curl", "Smallx"), P("Headers, directories, server and PHP issues", "Smallx")],
    [P("Research", "Smallx"), P("NVD/CVE references", "Smallx"), P("Verify IDs, scores and fixes", "Smallx")],
], colWidths=[1.15*inch, 2.35*inch, 2.95*inch])
method.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#183153")), ("TEXTCOLOR", (0,0), (-1,0), colors.white), ("GRID", (0,0), (-1,-1), 0.45, colors.HexColor("#cbd5e1")), ("VALIGN", (0,0), (-1,-1), "TOP"), ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5), ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 5)]))
story.append(method)
story.append(P("Validation approach:", "H2x"))
story.append(P("Nmap and Nikto output were treated as indicators, not automatic proof. Findings were compared with exact service versions and known CVE/vendor information. A negative Samba script result was not used to declare the service safe."))
story.append(PageBreak())

# Page 4 - Passive recon and ports
story.append(P("3. Passive Reconnaissance", "H1x"))
passive = Table([
    [P("Fact", "Smallx"), P("Meaning", "Smallx"), P("Possible misuse", "Smallx")],
    [P("nmap.org public DNS resolved to IPv4 50.116.1.184 and an IPv6 address.", "Smallx"), P("An address record identifies public infrastructure.", "Smallx"), P("An attacker may build a target list or select infrastructure for phishing or service abuse.", "Smallx")],
    [P("MX records use Google mail servers.", "Smallx"), P("Inbound mail is handled by configured Google mail hosts.", "Smallx"), P("Email targeting and impersonation may be guided by public MX names.", "Smallx")],
    [P("NS records identify ns1–ns5.linode.com.", "Smallx"), P("Linode nameservers are authoritative for the domain.", "Smallx"), P("Misconfiguration or DNS takeover conditions could be investigated.", "Smallx")],
    [P("Verified certificate names include nmap.org, www.nmap.org, issues.nmap.org, svn.nmap.org and www.svn.nmap.org.", "Smallx"), P("Certificate transparency records disclose public host names and naming patterns.", "Smallx"), P("An attacker could enumerate legacy or forgotten hosts; unused names should be retired or monitored.", "Smallx")],
], colWidths=[2.35*inch, 2.0*inch, 2.15*inch])
passive.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#183153")), ("TEXTCOLOR", (0,0), (-1,0), colors.white), ("GRID", (0,0), (-1,-1), 0.45, colors.HexColor("#cbd5e1")), ("VALIGN", (0,0), (-1,-1), "TOP"), ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5), ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 5)]))
story.append(passive)
story.append(P("4. Open Ports and Services", "H1x"))
ports = Table([
    [P("Port", "Smallx"), P("Service", "Smallx"), P("Observed version / risk", "Smallx")],
    [P("21/tcp", "Smallx"), P("FTP", "Smallx"), P("vsftpd 2.3.4 - backdoor/anonymous FTP", "Smallx")],
    [P("22/tcp", "Smallx"), P("SSH", "Smallx"), P("OpenSSH 4.7p1 Debian", "Smallx")],
    [P("23/tcp", "Smallx"), P("Telnet", "Smallx"), P("Linux telnetd - cleartext", "Smallx")],
    [P("25/tcp", "Smallx"), P("SMTP", "Smallx"), P("Postfix; weak/obsolete TLS settings", "Smallx")],
    [P("53/tcp", "Smallx"), P("DNS", "Smallx"), P("ISC BIND 9.4.2", "Smallx")],
    [P("80/tcp", "Smallx"), P("HTTP", "Smallx"), P("Apache 2.2.8 / PHP 5.2.4 / WebDAV", "Smallx")],
    [P("139,445/tcp", "Smallx"), P("Samba", "Smallx"), P("Samba 3.0.20-Debian", "Smallx")],
    [P("1524/tcp", "Smallx"), P("Ingreslock", "Smallx"), P("Metasploitable bind shell / root shell", "Smallx")],
    [P("2049/tcp", "Smallx"), P("NFS", "Smallx"), P("NFS 2-4; export exposure to investigate", "Smallx")],
    [P("2121, 21/tcp", "Smallx"), P("FTP", "Smallx"), P("ProFTPD 1.3.1", "Smallx")],
    [P("3306/tcp", "Smallx"), P("MySQL", "Smallx"), P("MySQL 5.0.51a", "Smallx")],
    [P("5900/tcp", "Smallx"), P("VNC", "Smallx"), P("VNC 3.3; remote GUI service", "Smallx")],
    [P("6667,6697/tcp", "Smallx"), P("IRC", "Smallx"), P("Trojaned UnrealIRCd", "Smallx")],
], colWidths=[1.05*inch, 1.25*inch, 4.2*inch])
ports.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#183153")), ("TEXTCOLOR", (0,0), (-1,0), colors.white), ("GRID", (0,0), (-1,-1), 0.45, colors.HexColor("#cbd5e1")), ("VALIGN", (0,0), (-1,-1), "TOP"), ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5), ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
story.append(ports)
story.append(PageBreak())

# Page 5 - Findings 1-3
story.append(P("5. Security Findings", "H1x"))

findings1 = [
    ("F1 - VSFTPD 2.3.4 backdoor", "192.168.164.130:21/tcp (FTP)", "CVE-2011-2523 | CVSS 9.8 Critical (CVSS v3.x)", "Nmap service/version output and ftp-vsftpd-backdoor NSE result reported the backdoor and uid=0(root).", "An attacker could obtain a root command shell if the backdoor behavior is reachable.", "Remove the package or replace VSFTPD 2.3.4 with a supported release; block port 21 or use SFTP behind restricted access.", "Critical", "S5 / FTP Nmap output"),
    ("F2 - Samba 3.0.20-Debian legacy exposure", "192.168.164.130:139,445/tcp (Samba)", "CVE-2007-2447 | CVSS 6.0 Medium (CVSS v2)", "Smb-os-discovery identified Samba 3.0.20-Debian. The smb-vuln NSE output was negative or inconclusive, so exploitation was not confirmed.", "The exact legacy service is exposed and may allow unauthorized share access or command execution only under specific Samba configurations.", "Upgrade Samba to a vendor-supported release, restrict SMB to approved hosts, disable unused shares, and enforce least-privilege permissions.", "Medium", "Samba OS discovery, smb-vuln and CVSS result text output"),
    ("F3 - Root bind shell on port 1524", "192.168.164.130:1524/tcp (Ingreslock/bindshell)", "No CVE identified | No CVSS assigned; locally rated Critical", "Full service scan labeled port 1524 as 'ingreslock' and reported a Metasploitable root shell service. A live connection and command-output capture remain recommended.", "A reachable bind shell could provide direct system control and potentially root-level compromise.", "Remove or disable the bind-shell service; rebuild the host; block ingress to port 1524 at the firewall.", "Critical", "S5 / full-port-version-scan.txt"),
]
for title, affected, cve, evidence, impact, fix, severity, refs in findings1:
    story.append(P(title, "FindingTitle"))
    data = [[P("Affected", "Smallx"), P(affected, "Smallx")], [P("CVE / CVSS", "Smallx"), P(cve, "Smallx")], [P("Evidence", "Smallx"), P(evidence, "Smallx")], [P("Impact", "Smallx"), P(impact, "Smallx")], [P("Fix", "Smallx"), P(fix, "Smallx")], [P("Severity", "Smallx"), P(severity, "Smallx")], [P("Evidence reference", "Smallx"), P(refs, "Smallx")]]
    ft = Table(data, colWidths=[1.25*inch, 5.2*inch])
    ft.setStyle(TableStyle([("BACKGROUND", (0,0), (0,-1), colors.HexColor("#edf4f7")), ("GRID", (0,0), (-1,-1), 0.45, colors.HexColor("#cbd5e1")), ("VALIGN", (0,0), (-1,-1), "TOP"), ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5), ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
    story.append(ft)
    story.append(Spacer(1, 5))
story.append(PageBreak())

# Page 6 - Findings 4-7 and remediation
story.append(P("5. Findings and Remediation (continued)", "H1x"))
findings2 = [
    ("F4 - Trojaned UnrealIRCd service", "192.168.164.130:6667/6697/tcp (IRC)", "No specific CVE confirmed | No CVSS assigned; locally rated Critical", "Nmap vulnerability script output stated: 'Looks like trojaned version of unrealircd'.", "The installation may provide an unauthorized backdoor or remote command capability.", "Remove UnrealIRCd; rebuild the server; verify package integrity and scan for persistence.", "Critical", "S5 / nmap-vuln.txt"),
    ("F5 - Telnet cleartext remote administration", "192.168.164.130:23/tcp", "No CVE | Self-rated 8.1 High", "Linux telnetd is exposed by the full scan.", "Credentials and session content can be intercepted or modified on the network.", "Disable Telnet and use SSH with key-based authentication; restrict management ports with a firewall.", "High", "Full port/version scan"),
    ("F6 - Legacy NFS exposure", "192.168.164.130:2049/tcp", "No CVE identified | No CVSS assigned; locally rated Medium", "NFS 2-4 and mountd/nlockmgr services were reachable; export permissions and read/write access were not verified.", "Weakly restricted exports could permit unauthorized file access or disclosure.", "Disable NFS if unused; require network restrictions; export only required directories with read-only or least-privilege permissions.", "Medium", "Full scan / challenge task 2049"),
    ("F7 - Legacy web stack and unsafe exposure", "192.168.164.130:80/tcp", "CVE-2011-3192: CVSS 7.8 High (CVSS v2); CVE-2008-0599: CVSS 9.8 Critical for affected PHP versions", "Nikto found Apache 2.2.8, PHP 5.2.4, phpinfo exposure, directory indexing, TRACE enabled, missing security headers and administrative/web files.", "Information disclosure and a larger exploitation surface may enable credential theft or server compromise.", "Retire Apache/PHP, remove phpinfo and index listings, disable TRACE/WebDAV, harden headers, hide admin tools and place the application behind modern TLS.", "High", "S6 / nikto-port-80.txt and CVSS result text output"),
]
for title, affected, cve, evidence, impact, fix, severity, refs in findings2:
    story.append(P(title, "FindingTitle"))
    data = [[P("Affected", "Smallx"), P(affected, "Smallx")], [P("CVE / CVSS", "Smallx"), P(cve, "Smallx")], [P("Evidence", "Smallx"), P(evidence, "Smallx")], [P("Impact", "Smallx"), P(impact, "Smallx")], [P("Fix", "Smallx"), P(fix, "Smallx")], [P("Severity", "Smallx"), P(severity, "Smallx")], [P("Evidence reference", "Smallx"), P(refs, "Smallx")]]
    ft = Table(data, colWidths=[1.25*inch, 5.2*inch])
    ft.setStyle(TableStyle([("BACKGROUND", (0,0), (0,-1), colors.HexColor("#edf4f7")), ("GRID", (0,0), (-1,-1), 0.45, colors.HexColor("#cbd5e1")), ("VALIGN", (0,0), (-1,-1), "TOP"), ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5), ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
    story.append(ft)
    story.append(Spacer(1, 4))
story.append(P("Prioritized remediation", "H2x"))
remediation = Table([
    [P("Priority", "Smallx"), P("Action", "Smallx")],
    [P("0 - Immediately", "Smallx"), P("Keep Metasploitable 2 off bridged/NAT networks. Retire or rebuild it; remove VSFTPD 2.3.4 backdoor, port 1524 bind shell and trojaned IRC.", "Smallx")],
    [P("1 - Days", "Smallx"), P("Disable Telnet, NFS and unused services; upgrade Samba; isolate management/database ports.", "Smallx")],
    [P("2 - Weeks", "Smallx"), P("Replace Apache/PHP and legacy databases; remove directory listing, phpinfo, TRACE and weak TLS; enforce HTTPS and headers.", "Smallx")],
], colWidths=[1.45*inch, 5.0*inch])
remediation.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#183153")), ("TEXTCOLOR", (0,0), (-1,0), colors.white), ("GRID", (0,0), (-1,-1), 0.45, colors.HexColor("#cbd5e1")), ("VALIGN", (0,0), (-1,-1), "TOP"), ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5), ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
story.append(remediation)
story.append(PageBreak())

# Page 7 - Conclusion and submission
story.append(P("6. Conclusion and Lessons Learned", "H1x"))
story.append(P("The Metasploitable 2 lab demonstrated that an old server can expose many independent paths to compromise. The full 65,535-port scan found services that the quick top-port scan missed, and exact version detection was essential for matching software with CVE/CVSS information. This project also showed why negative Nmap script output must be verified rather than assumed safe."))
story.append(P("The most important lesson is to prioritize confirmed remote command-execution and unauthorized root-shell paths first. A layered fix should combine isolation, rapid decommissioning or rebuilding, service removal, supported software, least-privilege configuration, network segmentation and continuous verification."))
story.append(P("Submission evidence checklist", "H2x"))
checklist = Table([
    [P("Item", "Smallx"), P("Required status", "Smallx")],
    [P("Report PDF", "Smallx"), P("Included: this report", "Smallx")],
    [P("Screenshots S1-S6", "Smallx"), P("The automation script created screenshot names; ensure the six PNG files are in the final ZIP.", "Smallx")],
    [P("Text outputs", "Smallx"), P("Include full scan, Nmap vuln, FTP, Samba, Nikto and CVE result text files from the Kali project folder.", "Smallx")],
    [P("Challenge evidence", "Smallx"), P("Add telnet/1524/NFS investigation notes and screenshots if required by the trainer.", "Smallx")],
    [P("Cleanup", "Smallx"), P("Shut down Metasploitable and Kali; keep Metasploitable on Host-only only.", "Smallx")],
], colWidths=[1.7*inch, 4.75*inch])
checklist.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#183153")), ("TEXTCOLOR", (0,0), (-1,0), colors.white), ("GRID", (0,0), (-1,-1), 0.45, colors.HexColor("#cbd5e1")), ("VALIGN", (0,0), (-1,-1), "TOP"), ("LEFTPADDING", (0,0), (-1,-1), 6), ("RIGHTPADDING", (0,0), (-1,-1), 6), ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 5)]))
story.append(checklist)
story.append(P("Evidence note", "H2x"))
story.append(P("This report was prepared from the attached Kali terminal output and the project procedure. The exact Kali folder generated by the script is under <b>/root/Cybersecurity-Mini-Project</b>, with ZIP output <b>/root/MAHARSH EWS_MiniProject.zip</b>."))
story.append(P("Prepared for academic/lab use only - authorization and scope were limited to the intentionally vulnerable Metasploitable 2 host.", "CoverSub"))

doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUTPUT)
