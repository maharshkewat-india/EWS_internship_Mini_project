from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

OUTPUT = r"e:\Mini Project For EWS\EWB_Cybersecurity_MiniProject_Report.pdf"

NAVY = colors.HexColor("#183153")
TEAL = colors.HexColor("#1f6f78")
PALE_TEAL = colors.HexColor("#edf4f7")
INK = colors.HexColor("#263238")
MUTED = colors.HexColor("#64748b")
LINE = colors.HexColor("#d9e2ec")
WHITE = colors.white
RED = colors.HexColor("#b42318")
AMBER = colors.HexColor("#b54708")
GREEN = colors.HexColor("#027a48")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverKicker", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=11, leading=14, alignment=TA_CENTER, textColor=TEAL, spaceAfter=12))
styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=28, leading=34, alignment=TA_CENTER, textColor=NAVY, spaceAfter=14))
styles.add(ParagraphStyle(name="CoverSub", parent=styles["Normal"], fontName="Helvetica", fontSize=12, leading=17, alignment=TA_CENTER, textColor=MUTED, spaceAfter=8))
styles.add(ParagraphStyle(name="PageKicker", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.5, leading=10, textColor=TEAL, spaceAfter=3))
styles.add(ParagraphStyle(name="H1x", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=18, leading=22, textColor=NAVY, spaceBefore=2, spaceAfter=12))
styles.add(ParagraphStyle(name="H2x", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=TEAL, spaceBefore=8, spaceAfter=5))
styles.add(ParagraphStyle(name="Bodyx", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.5, leading=13.5, textColor=INK, spaceAfter=6))
styles.add(ParagraphStyle(name="Smallx", parent=styles["BodyText"], fontName="Helvetica", fontSize=7.8, leading=10.2, textColor=INK))
styles.add(ParagraphStyle(name="SmallBold", parent=styles["BodyText"], fontName="Helvetica-Bold", fontSize=7.8, leading=10.2, textColor=NAVY))
styles.add(ParagraphStyle(name="FindingTitle", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11.5, leading=14, textColor=NAVY, spaceBefore=5, spaceAfter=6))


def P(text, style="Bodyx"):
    return Paragraph(text, styles[style])


def cover_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#1a2438"))
    canvas.rect(0, 0, A4[0], A4[1], stroke=0, fill=1)

    # Minimal EWB wordmark and header accent, matched to the student guide cover.
    canvas.setFillColor(colors.HexColor("#98d9d6"))
    canvas.rect(doc.leftMargin, A4[1] - 0.82 * inch, 0.58 * inch, 0.025 * inch, stroke=0, fill=1)
    canvas.setFillColor(colors.HexColor("#4fa7c7"))
    canvas.rect(doc.leftMargin + 0.42 * inch, A4[1] - 0.82 * inch, 0.58 * inch, 0.025 * inch, stroke=0, fill=1)

    center_x = A4[0] / 2
    canvas.setFont("Helvetica-Bold", 58)
    canvas.setFillColor(colors.white)
    canvas.drawString(center_x - 112, A4[1] - 2.70 * inch, "EW")
    canvas.setFillColor(colors.HexColor("#2594ca"))
    canvas.drawString(center_x + 2, A4[1] - 2.70 * inch, "B")

    canvas.setFont("Helvetica-Bold", 27)
    canvas.setFillColor(colors.white)
    canvas.drawCentredString(center_x, A4[1] - 3.18 * inch, "C O U R S E S")
    canvas.setFont("Helvetica", 11.5)
    canvas.setFillColor(colors.HexColor("#f4f6f8"))
    canvas.drawString(center_x - 170, A4[1] - 3.48 * inch, "LEARN.")
    canvas.setFillColor(colors.HexColor("#2594ca"))
    canvas.drawString(center_x - 112, A4[1] - 3.48 * inch, "ELEVATE.")
    canvas.setFillColor(colors.HexColor("#f4f6f8"))
    canvas.drawString(center_x - 39, A4[1] - 3.48 * inch, "EMPOWER.")

    canvas.setFont("Helvetica-Bold", 10.5)
    canvas.setFillColor(colors.HexColor("#c8ff55"))
    canvas.drawCentredString(center_x, A4[1] - 4.18 * inch, "CYBERSECURITY  ·  MINI PROJECT")

    canvas.setFont("Helvetica-Bold", 27)
    canvas.setFillColor(colors.white)
    canvas.drawCentredString(center_x, A4[1] - 4.74 * inch, "Security Assessment")
    canvas.setFont("Helvetica-Bold", 15)
    canvas.setFillColor(colors.HexColor("#2594ca"))
    canvas.drawCentredString(center_x, A4[1] - 5.12 * inch, "Recon  ·  Scanning  ·  Vulnerability Analysis")

    canvas.setStrokeColor(colors.HexColor("#d9e2ec"))
    canvas.setLineWidth(1)
    canvas.line(center_x - 96, A4[1] - 5.34 * inch, center_x + 96, A4[1] - 5.34 * inch)

    canvas.setFont("Helvetica", 10.5)
    canvas.setFillColor(colors.HexColor("#aab3c4"))
    canvas.drawCentredString(center_x, A4[1] - 5.68 * inch, "Assess a vulnerable server in your own lab, step by step,")
    canvas.drawCentredString(center_x, A4[1] - 5.92 * inch, "and report what you found and how to fix it.")

    canvas.setFillColor(colors.HexColor("#1d2a40"))
    canvas.rect(doc.leftMargin, A4[1] - 7.17 * inch, doc.width, 0.012 * inch, stroke=0, fill=1)
    canvas.setFont("Helvetica", 10)
    canvas.setFillColor(colors.HexColor("#aab3c4"))
    canvas.drawCentredString(center_x - 95, A4[1] - 7.02 * inch, "Trainer: Bhanu Prakash")
    canvas.drawCentredString(center_x + 98, A4[1] - 7.02 * inch, "Level: Beginner to Intermediate")

    canvas.setFont("Helvetica", 11)
    canvas.setFillColor(colors.HexColor("#aab3c4"))
    canvas.drawString(doc.leftMargin, A4[1] - 8.05 * inch, "Student name:")
    canvas.drawString(doc.leftMargin, A4[1] - 8.40 * inch, "Batch:")
    canvas.drawString(doc.leftMargin, A4[1] - 8.75 * inch, "Submission date:")

    canvas.setFillColor(colors.HexColor("#2594ca"))
    canvas.setFont("Helvetica-Bold", 11)
    canvas.drawString(doc.leftMargin + 108, A4[1] - 8.05 * inch, "MAHARSH KEWAT")
    canvas.drawString(doc.leftMargin + 108, A4[1] - 8.40 * inch, "Batch 4")
    canvas.drawString(doc.leftMargin + 108, A4[1] - 8.75 * inch, "25 December 2026")

    canvas.setStrokeColor(colors.HexColor("#5f6a7d"))
    canvas.setLineWidth(0.6)
    canvas.line(doc.leftMargin + 108, A4[1] - 8.12 * inch, doc.leftMargin + 270, A4[1] - 8.12 * inch)
    canvas.line(doc.leftMargin + 108, A4[1] - 8.47 * inch, doc.leftMargin + 270, A4[1] - 8.47 * inch)
    canvas.line(doc.leftMargin + 108, A4[1] - 8.82 * inch, doc.leftMargin + 270, A4[1] - 8.82 * inch)

    canvas.setFillColor(colors.HexColor("#1d2a40"))
    canvas.rect(0, 0, A4[0], 0.48 * inch, stroke=0, fill=1)
    canvas.setFont("Helvetica-Bold", 10.5)
    canvas.setFillColor(colors.white)
    canvas.drawString(doc.leftMargin, 0.17 * inch, "EWB COURSES")
    canvas.setFont("Helvetica", 8.5)
    canvas.setFillColor(colors.HexColor("#8794a8"))
    canvas.drawRightString(doc.width + doc.leftMargin, 0.17 * inch, "Learn.  Elevate.  Empower.")
    canvas.restoreState()


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, A4[1] - 0.50 * inch, A4[0], 0.50 * inch, stroke=0, fill=1)
    canvas.setFont("Helvetica-Bold", 9.5)
    canvas.setFillColor(colors.white)
    canvas.drawString(doc.leftMargin, A4[1] - 0.32 * inch, "EWB COURSES")
    canvas.setFont("Helvetica", 8.5)
    canvas.setFillColor(colors.HexColor("#bac4d4"))
    canvas.drawRightString(doc.width + doc.leftMargin, A4[1] - 0.32 * inch, "Cybersecurity Mini Project")

    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.6)
    canvas.line(doc.leftMargin, 0.55 * inch, doc.width + doc.leftMargin, 0.55 * inch)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(doc.leftMargin, 0.34 * inch, "© EWB Courses")
    canvas.drawCentredString(doc.width / 2 + doc.leftMargin, 0.34 * inch, "Trainer: Bhanu Prakash")
    canvas.drawRightString(doc.width + doc.leftMargin, 0.34 * inch, f"Page {doc.page - 1}")
    canvas.restoreState()


def styled_table(rows, widths, header=True):
    table = Table(rows, colWidths=widths, repeatRows=1 if header else 0)
    commands = [
        ("GRID", (0, 0), (-1, -1), 0.45, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    if header:
        commands += [("BACKGROUND", (0, 0), (-1, 0), NAVY), ("TEXTCOLOR", (0, 0), (-1, 0), WHITE)]
    table.setStyle(TableStyle(commands))
    return table


def page_heading(step, title, subtitle=""):
    story.append(P(f"PROGRESS  ·  Step {step} of 8", "PageKicker"))
    story.append(P(title, "H1x"))
    if subtitle:
        story.append(P(subtitle, "Bodyx"))


doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    rightMargin=0.55 * inch,
    leftMargin=0.55 * inch,
    topMargin=0.62 * inch,
    bottomMargin=0.65 * inch,
    title="Cybersecurity Mini Project - Security Assessment Report",
    author="MAHARSH KEWAT",
)

story = []

# Page 1 - Cover rendered directly by cover_page to match the guide.
story.append(Spacer(1, 1))
story.append(PageBreak())

# Page 2 - Executive Summary
page_heading(1, "Executive Summary", "A concise view of scope, evidence, priority and recommended action.")
story.append(P("This assessment was performed only against Metasploitable 2 at <b>192.168.164.130</b>. The Kali host was on the VirtualBox Host-only network <b>192.168.164.0/24</b>. The work included passive public-domain research, host discovery, quick and full TCP scanning, service detection, safe Nmap vulnerability scripts, Nikto web review and CVE/CVSS research."))
story.append(P("The quick scan found 18 open TCP ports and the full scan found 30. The strongest finding was the VSFTPD 2.3.4 backdoor, where Nmap returned <b>uid=0(root)</b>. Additional critical or high-priority concerns included a port 1524 root bind shell, a possible trojaned UnrealIRCd service, Telnet, legacy Samba and an outdated Apache/PHP stack."))
summary = styled_table([
    [P("Project status", "SmallBold"), P("Evidence", "SmallBold")],
    [P("Overall risk", "Smallx"), P("CRITICAL", "Smallx")],
    [P("Highest-confidence finding", "Smallx"), P("VSFTPD 2.3.4 backdoor - CVE-2011-2523 - 9.8 Critical", "Smallx")],
    [P("Immediate actions", "Smallx"), P("Isolate or retire the host; remove backdoor/bind-shell paths; rebuild legacy services", "Smallx")],
    [P("Business impact", "Smallx"), P("Potential remote command execution, unauthorized access and denial of service", "Smallx")],
], [1.55 * inch, 4.75 * inch])
story.append(summary)
story.append(P("<b>Key terms:</b> Vulnerability is a weakness, threat is a potential exploiter, exploit uses a weakness, and risk combines likelihood and impact. CVE identifies a known vulnerability, CVSS provides severity, a port identifies a numbered network service, and recon/scanning identify information and exposure."))
story.append(P("A production environment would require containment and decommissioning or rebuilding, because incremental patching would not address all confirmed legacy and direct-access paths.", "Bodyx"))
story.append(PageBreak())

# Page 3 - Scope and method
page_heading(2, "Scope and Method", "Rules, tools and validation approach.")
story.append(P("<b>In scope:</b> Metasploitable 2 at 192.168.164.130, the private Host-only subnet, passive nmap.org research, host discovery, port/service enumeration, safe Nmap NSE checks, Nikto web review and CVE/CVSS research."))
story.append(P("<b>Out of scope:</b> Internet targets, college/home networks, password guessing, harmful exploit payloads and actions intended to damage or persist on the target. No public system or real production service was targeted."))
method = styled_table([
    [P("Phase", "SmallBold"), P("Tool / command", "SmallBold"), P("Purpose", "SmallBold")],
    [P("Passive recon", "Smallx"), P("whois, dig, nslookup, crt.sh", "Smallx"), P("Ownership, DNS and certificate information", "Smallx")],
    [P("Host discovery", "Smallx"), P("nmap -sn 192.168.164.0/24", "Smallx"), P("Identify live hosts", "Smallx")],
    [P("Port scanning", "Smallx"), P("nmap -T4 -F; nmap -p- -sV", "Smallx"), P("Quick and complete TCP exposure", "Smallx")],
    [P("Vulnerability checks", "Smallx"), P("nmap --script=vuln; FTP/Samba scripts", "Smallx"), P("Collect service-specific indicators", "Smallx")],
    [P("Web review", "Smallx"), P("Nikto, curl", "Smallx"), P("Headers, directories and web configuration", "Smallx")],
], [1.25 * inch, 2.35 * inch, 2.7 * inch])
story.append(method)
story.append(P("Lab setup and rules", "H2x"))
story.append(P("VirtualBox used Metasploitable 2 with Host-only Adapter 1 and Kali/Parrot on Host-only network; Kali used NAT only for separate internet access if needed. The target was 192.168.164.130, Kali was 192.168.164.131, and the Host-only subnet was 192.168.164.0/24. Metasploitable was never put on Bridged or external networking. Evidence: interfaces.txt, interfaces-brief.txt and target.txt."))
story.append(P("Validation approach", "H2x"))
story.append(P("Nmap and Nikto results were treated as indicators, not automatic proof. Findings were compared with exact service versions and CVE/CVSS records. Negative Samba script results were not used to declare the service safe."))
story.append(PageBreak())

# Page 4 - Passive reconnaissance
page_heading(3, "Passive Reconnaissance", "Public-domain ownership, DNS and certificate evidence.")
passive = styled_table([
    [P("Fact", "SmallBold"), P("Meaning", "SmallBold"), P("Possible misuse", "SmallBold")],
    [P("nmap.org; Dynadot registrar", "Smallx"), P("Public WHOIS ownership and registration details", "Smallx"), P("Public targeting or impersonation research", "Smallx")],
    [P("A: 50.116.1.184", "Smallx"), P("IPv4 address record", "Smallx"), P("Infrastructure and address enumeration", "Smallx")],
    [P("MX: Google Mail; NS: Linode", "Smallx"), P("Mail and authoritative DNS providers", "Smallx"), P("Email targeting or DNS misconfiguration review", "Smallx")],
    [P("Certificate names", "Smallx"), P("nmap.org, www.nmap.org, issues.nmap.org, svn.nmap.org, www.svn.nmap.org", "Smallx"), P("Host enumeration and forgotten-service discovery", "Smallx")],
], [2.2 * inch, 2.0 * inch, 2.1 * inch])
story.append(passive)
story.append(P("WHOIS details", "H2x"))
whois = styled_table([
    [P("Field", "SmallBold"), P("Recorded value", "SmallBold")],
    [P("Registrar", "Smallx"), P("Dynadot Inc", "Smallx")],
    [P("Creation date", "Smallx"), P("18 January 1999", "Smallx")],
    [P("Expiry date", "Smallx"), P("18 January 2032", "Smallx")],
    [P("Name servers", "Smallx"), P("ns1-ns5.linode.com", "Smallx")],
], [1.55 * inch, 4.75 * inch])
story.append(whois)
story.append(P("DNS TXT records included SPF and Google site-verification values. Certificate transparency evidence came from 88 successful JSON records; subdomains are public inventory data, not proof of vulnerability.", "Smallx"))
story.append(P("<b>Browser and certificate evidence:</b> A real browser screenshot of the search <b>site:nmap.org filetype:pdf</b> is saved as S2.png. The screenshot shows public PDF documents hosted on nmap.org. Certificate transparency evidence from crt.sh is recorded separately for subdomain discovery.", "Smallx"))
story.append(PageBreak())

# Page 5 - Open ports
page_heading(4, "Open Ports and Services", "The full scan identified 30 open TCP ports.")
ports = styled_table([
    [P("Port", "SmallBold"), P("Service", "SmallBold"), P("Observed version / assessment", "SmallBold")],
    [P("21", "Smallx"), P("FTP", "Smallx"), P("VSFTPD 2.3.4 - critical backdoor", "Smallx")],
    [P("22", "Smallx"), P("SSH", "Smallx"), P("OpenSSH 4.7p1 Debian", "Smallx")],
    [P("23", "Smallx"), P("Telnet", "Smallx"), P("Linux telnetd - cleartext", "Smallx")],
    [P("25", "Smallx"), P("SMTP", "Smallx"), P("Postfix - legacy TLS review", "Smallx")],
    [P("53", "Smallx"), P("DNS", "Smallx"), P("ISC BIND 9.4.2", "Smallx")],
    [P("80", "Smallx"), P("HTTP", "Smallx"), P("Apache 2.2.8 / PHP 5.2.4", "Smallx")],
    [P("139, 445", "Smallx"), P("Samba", "Smallx"), P("Samba 3.0.20-Debian context", "Smallx")],
    [P("1524", "Smallx"), P("Ingress bind shell", "Smallx"), P("Metasploitable root shell", "Smallx")],
    [P("2049", "Smallx"), P("NFS", "Smallx"), P("NFS 2-4 - exports unverified", "Smallx")],
    [P("2121", "Smallx"), P("FTP", "Smallx"), P("ProFTPD 1.3.1", "Smallx")],
    [P("3306", "Smallx"), P("MySQL", "Smallx"), P("MySQL 5.0.51a", "Smallx")],
    [P("5900", "Smallx"), P("VNC", "Smallx"), P("VNC 3.3", "Smallx")],
    [P("6667, 6697", "Smallx"), P("IRC", "Smallx"), P("Possible trojaned UnrealIRCd", "Smallx")],
    [P("8180", "Smallx"), P("HTTP", "Smallx"), P("Apache Tomcat/Coyote 1.1", "Smallx")],
], [0.9 * inch, 1.2 * inch, 4.2 * inch])
story.append(ports)
story.append(PageBreak())

# Page 6 - Findings 1-3
page_heading(5, "Security Findings 1-3", "Evidence, impact and remediation for the highest-priority exposure.")
findings1 = [
    ("F1 - VSFTPD 2.3.4 backdoor", "Affected: 192.168.164.130:21/tcp - FTP", "CVE-2011-2523 - CVSS 3.1 9.8 Critical", "Evidence: ftp-vsftpd-backdoor.txt returned uid=0(root); S5 vulnerability screenshot documents the finding.", "Impact: Possible unauthorized remote root command execution.", "Fix: Remove or replace VSFTPD 2.3.4; block port 21 or use restricted SFTP.", "CRITICAL"),
    ("F2 - Samba legacy exposure", "Affected: 192.168.164.130:139,445/tcp - Samba", "CVE-2007-2447 - CVSS 2.0 6.0 Medium", "Evidence: Samba 3.0.20-Debian was identified; smb-vuln output was negative or inconclusive. S5 is the saved vulnerability evidence screenshot.", "Impact: Share access or command execution may be possible only under specific configurations.", "Fix: Upgrade Samba, restrict SMB hosts, remove unused shares and apply least privilege.", "MEDIUM"),
    ("F3 - Root bind shell", "Affected: 192.168.164.130:1524/tcp - Ingreslock", "No CVE or CVSS; locally rated Critical", "Evidence: The full scan explicitly labeled the service as a Metasploitable root shell. No live connection or command-output screenshot was saved.", "Impact: A reachable shell could provide direct or root-level system control.", "Fix: Remove or disable the bind shell, rebuild the host and block port 1524.", "CRITICAL"),
]
for title, affected, cve, evidence, impact, fix, severity in findings1:
    story.append(P(title, "FindingTitle"))
    rows = styled_table([
        [P("Affected", "SmallBold"), P(affected, "Smallx")],
        [P("CVE / CVSS", "SmallBold"), P(cve, "Smallx")],
        [P("Evidence", "SmallBold"), P(evidence, "Smallx")],
        [P("Impact", "SmallBold"), P(impact, "Smallx")],
        [P("Fix", "SmallBold"), P(fix, "Smallx")],
        [P("Priority", "SmallBold"), P(severity, "Smallx")],
    ], [1.25 * inch, 5.05 * inch], header=False)
    story.append(rows)
    story.append(Spacer(1, 4))
story.append(PageBreak())

# Page 7 - Findings 4-7
page_heading(6, "Security Findings 4-7", "Legacy, cleartext and web-stack exposure requiring remediation.")
findings2 = [
    ("F4 - Trojaned UnrealIRCd", "Affected: 192.168.164.130:6667/6697/tcp", "No specific CVE or CVSS; locally rated Critical", "Evidence: Nmap vulnerability output said the UnrealIRCd looked trojaned.", "Fix: Remove UnrealIRCd, rebuild the server and verify package integrity.", "CRITICAL"),
    ("F5 - Telnet cleartext service", "Affected: 192.168.164.130:23/tcp", "No CVE; locally rated High", "Evidence: The full scan identified Linux telnetd.", "Fix: Disable Telnet and use SSH with keys and firewall restrictions.", "HIGH"),
    ("F6 - Legacy NFS exposure", "Affected: 192.168.164.130:2049/tcp", "No CVE or CVSS; locally rated Medium", "Evidence: NFS 2-4, mountd and nlockmgr were reachable in the full scan; no export, read or write test was saved.", "Fix: Disable NFS if unused and restrict exports to approved hosts.", "MEDIUM"),
    ("F7 - Legacy web stack", "Affected: 192.168.164.130:80/tcp", "CVE-2011-3192 7.8 High; CVE-2008-0599 9.8 Critical for affected PHP versions", "Evidence: Apache 2.2.8, PHP 5.2.4, phpinfo, TRACE, directory listing and missing headers.", "Fix: Replace legacy software, remove exposed files and enforce modern TLS and headers.", "HIGH"),
]
for title, affected, cve, evidence, fix, severity in findings2:
    story.append(P(title, "FindingTitle"))
    rows = styled_table([
        [P("Affected / CVSS", "SmallBold"), P(f"{affected}<br/> {cve}", "Smallx")],
        [P("Evidence", "SmallBold"), P(evidence, "Smallx")],
        [P("Fix", "SmallBold"), P(fix, "Smallx")],
        [P("Priority", "SmallBold"), P(severity, "Smallx")],
    ], [1.25 * inch, 5.05 * inch], header=False)
    story.append(rows)
    story.append(Spacer(1, 3))
story.append(PageBreak())

# Page 8 - Remediation and conclusion
page_heading(8, "Remediation and Conclusion", "Prioritized actions and submission evidence.")
remediation = styled_table([
    [P("Priority", "SmallBold"), P("Action", "SmallBold")],
    [P("0 - Immediately", "Smallx"), P("Keep the host Host-only; isolate, decommission or rebuild; remove VSFTPD 2.3.4, port 1524 and UnrealIRCd.", "Smallx")],
    [P("1 - Days", "Smallx"), P("Disable Telnet, NFS and unused services; upgrade Samba; restrict database and management ports.", "Smallx")],
    [P("2 - Weeks", "Smallx"), P("Replace Apache/PHP and legacy databases; remove phpinfo/index listings; add modern TLS and security headers.", "Smallx")],
], [1.45 * inch, 4.85 * inch])
story.append(remediation)
story.append(P("Conclusion", "H2x"))
story.append(P("The lab demonstrated that an outdated server can expose many independent paths to compromise. The full 65,535-port scan found services missed by the quick common-port scan, and exact version detection was essential for CVE/CVSS matching. Negative Nmap script results were not treated as proof of safety."))
story.append(P("Submission evidence", "H2x"))
submission = styled_table([
    [P("Item", "SmallBold"), P("Status", "SmallBold")],
    [P("Report PDF", "Smallx"), P("Included", "Smallx")],
    [P("Screenshots", "Smallx"), P("S1 VM setup; S2 real browser search for site:nmap.org filetype:pdf; S3 interfaces; S4 scans; S5 vulnerability evidence; S6 Nikto", "Smallx")],
    [P("Scan and vulnerability text", "Smallx"), P("Quick/full scan, Nmap vuln, FTP, Samba and Nikto files", "Smallx")],
    [P("Passive evidence", "Smallx"), P("WHOIS, DNS, certificate JSON records and real site:nmap.org filetype:pdf browser search screenshot", "Smallx")],
    [P("NFS/1524 tests", "Smallx"), P("Not verified: no showmount/export/read-write or live bind-shell command output saved", "Smallx")],
], [1.45 * inch, 4.85 * inch])
story.append(submission)
story.append(Spacer(1, 8))
story.append(P("Prepared for academic/lab use only - authorization was limited to the isolated Metasploitable 2 host.", "CoverSub"))

doc.build(story, onFirstPage=cover_page, onLaterPages=header_footer)
print(OUTPUT)
