# Hire Wings – Cybersecurity Practical Assessment

This repository contains my submissions for the Hire Wings Cybersecurity Practical Assessment. It covers practical exercises in security log analysis, SOC monitoring, access control testing, and professional security communication.

## Assessment Overview

### Part 1 – Python Login Log Analysis
- Created a sample login activity dataset containing timestamps, IP addresses, usernames, and login results.
- Developed a Python script to identify IP addresses with more than 10 failed login attempts.
- Verified that IPs with exactly 10 failures are not flagged.
- Demonstrated a sequence of three failed login attempts followed by a successful login.
- Documented the initial incident response steps for the first 30 minutes.

### Part 2 – SOC Detection and Investigation
- Configured a lab environment using Wazuh and Sysmon.
- Created custom detection rules for Windows process execution events.
- Monitored `whoami.exe` and `systeminfo.exe` executions.
- Mapped the detections to relevant MITRE ATT&CK techniques.
- Reviewed generated alerts, investigated the activity, and documented the findings and limitations of automated analysis.

### Part 3 – Broken Access Control (IDOR)
- Tested OWASP Juice Shop in a local environment.
- Identified an Insecure Direct Object Reference (IDOR) vulnerability in the basket API.
- Modified a basket ID in an API request to test access to another user's data.
- Verified that the application returned an HTTP 200 response.
- Documented the vulnerability, evidence, root cause, and recommended server-side authorization fix.

### Part 4 – Access Review Communication
- Prepared a professional reminder email for a pending access review.
- Included the review deadline, required action, and an escalation path if the review could not be completed on time.

## Repository Structure

```text
hire-wings-cybersecurity-practical-assessment/
│
├── README.md
├── AI_DISCLOSURE.md
│
├── Part-1-Login-Log-Analysis/
│   ├── analyze_log.py
│   ├── incident_response.md
│   ├── login_logs.csv
│   └── output.png
│
├── Part-2-SOC-Lab/
│   ├── README.md
│   ├── SOC Lab – AI Investigation Findings
│   ├── systeminfo_custom_rule_100011.png
│   ├── systeminfo_gemini_analysis.png
│   ├── whoami_custom_rule_100010.png
│   ├── whoami_gemini_analysis.png
│   └── windows_endpoint.png
│
├── Part-3-Broken-Access-Control/
│   ├── Account_1_Empty_basket.png
│   ├── Account_1_basket_added_Apple_Pomace.png
│   ├── README.md
│   ├── how-would-i-fix
│   ├── request&response_before_modification.png
│   └── response_after_modifying_the_basket_id.png
│
└── Part-4-Access-Review-Email/
    ├── README.md
    └── email draft
```

```

## Tools and Technologies

- Python
- Wazuh
- Sysmon
- Windows
- MITRE ATT&CK
- OWASP Juice Shop
- REST APIs
- CSV

## Scope and Disclaimer

All testing was conducted in controlled lab environments using sample data and intentionally generated activity. The access control assessment was performed locally against OWASP Juice Shop.

## Author

**Manoj Kumar Emandi**
