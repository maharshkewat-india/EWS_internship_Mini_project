# EWS Internship Cybersecurity Mini Project

An evidence-backed cybersecurity mini project for an authorized, isolated lab. It documents network discovery and service enumeration against a Metasploitable 2 virtual machine, vulnerability-indicator analysis, passive reconnaissance, screenshots, and defensive recommendations.

## Project materials

- [Final assessment report](./EWB_Cybersecurity_MiniProject_Report.pdf)
- [Student project guide](<./EWB - Cybersecurity Mini Project - Student Guide.pdf>)
- [Project tasks and deliverables](./Cybersecurity-Mini-Project-Tasks.md)
- [Complete evidence, findings, and viva preparation](<./MAHARSH EWS_MiniProject/Cybersecurity-Mini-Project/README.md>)
- [Submission package ZIP](<./MAHARSH EWS_MiniProject.zip>)

The project folder contains the supporting scan outputs, passive-reconnaissance records, vulnerability-analysis results, finding template, and six screenshots. The project README inside that folder describes the evidence and assessment in more detail.

## Scope and authorization

The active scan evidence is for Metasploitable 2 at `192.168.164.130` on a VirtualBox host-only lab network. This is a private lab address, not a public target. Network scanning and security testing must only be performed against systems you own or have explicit permission to assess. The `nmap.org` material in the evidence folder is passive-reconnaissance documentation; do not treat it as authorization for active testing.

## Supporting scripts

- `generate_cybersecurity_report.py` generates the assessment report from the project evidence.
- `generate_cybersecurity_report_template.py` generates a report template.
- `run-cybersecurity-mini-project.sh` contains helper steps for the mini project. Review its scope and configure only an authorized lab target before running it.

Review the student guide and project tasks before using the scripts. Verify generated outputs against the original evidence before submitting a report.
