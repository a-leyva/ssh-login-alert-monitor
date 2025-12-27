# SSH Login Alert Monitor

## 📌 Overview
This project is a defensive cybersecurity tool that monitors Linux SSH authentication logs
(`/var/log/auth.log`) and generates alerts when successful SSH logins are detected.

It is designed to demonstrate blue-team skills such as log analysis, automation, and security
monitoring on Linux systems.

---

## 🔍 Features
- Monitors SSH login events in real time
- Detects successful logins
- Flags root logins
- Flags logins during suspicious hours (00:00–05:00)
- Displays clear console alerts
- Safe and ethical (local log analysis only)

---

## 🧠 Why This Matters
SSH is a common attack vector. Monitoring authentication logs is a fundamental task for:
- SOC Analysts
- Blue Team Engineers
- System Administrators
- Incident Responders

This project simulates a basic intrusion detection and alerting mechanism.

---

## ▶️ Usage

```bash
sudo python3 ssh_alert.py
