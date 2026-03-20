# Opus 2 IT Ops Toolkit — Windows/AAD/MDM Automation Dashboard

A demonstration IT operations toolkit simulating the support workflows at a global legal tech company. Built to showcase hands-on skills in Active Directory lifecycle management, Microsoft Intune MDM compliance reporting, Office 365 licence auditing, VPN health monitoring, and Freshservice ticket analytics.

## What This Demonstrates

Directly maps to Opus 2's IT Support Engineer requirements:

| JD Requirement | This Project |
|---|---|
| Active Directory, Domain Controllers | `ad_lifecycle.py` — AD user create/modify/disable/audit |
| Microsoft Intune / MDM | `intune_compliance.py` — compliance status report per device |
| Office 365 (SharePoint, Exchange, AAD) | `o365_licence_audit.py` — licence assignment audit and stale account detection |
| DNS / DHCP / VPN | `network_health.py` — DNS resolution checks, DHCP lease monitoring, Always On VPN connectivity |
| Freshservice / ServiceNow ticketing | `ticket_analytics.py` — SLA breach detection, repeat incident classification |
| Daily system checks, servers, backups | `system_health_dashboard.py` — aggregated health report across all monitored systems |
| Change Management, Patch Management | `patch_report.py` — pending patches, change advisory board (CAB) log |
| AV administration | `av_status.py` — antivirus definition age and scan status per endpoint |
| Supplier Management, Licensing | `licence_tracker.py` — licence pool vs assigned count, expiry alerts |

## Architecture

```
opus2-it-ops-toolkit-poc/
├── ad_lifecycle.py           # Active Directory user lifecycle (create/modify/disable/audit)
├── intune_compliance.py      # Intune MDM compliance status checker
├── o365_licence_audit.py     # Office 365 licence assignment audit
├── network_health.py         # DNS/DHCP/VPN health monitoring
├── ticket_analytics.py       # Freshservice/ServiceNow SLA breach & repeat incident classifier
├── system_health_dashboard.py # Aggregated daily health report
├── patch_report.py           # Patch Management and CAB change log
├── av_status.py              # AV definition age and scan status
├── licence_tracker.py        # Supplier licence pool management
├── sample_data/              # Sample JSON/CSV fixtures for demo runs
│   ├── users.json
│   ├── devices.json
│   ├── tickets.csv
│   ├── licences.json
│   └── network_endpoints.json
├── requirements.txt
└── README.md
```

## Key Modules

### `ad_lifecycle.py`
Simulates Active Directory user lifecycle operations:
- Joiner workflow: create user account, assign AD group memberships, enable mailbox
- Mover workflow: update OU, modify group memberships, update manager attribute
- Leaver workflow: disable account, revoke licences, archive mailbox, remove groups
- Audit report: stale accounts (inactive >90 days), privileged account review

```python
python ad_lifecycle.py --action joiner --user "j.smith" --department "Legal"
python ad_lifecycle.py --action audit --stale-days 90
```

### `intune_compliance.py`
Generates an MDM compliance status report:
- Lists devices by compliance state (Compliant / NonCompliant / Unknown)
- Flags devices with outdated OS versions (below Windows 11 22H2 / macOS 14.x)
- Reports devices missing BitLocker encryption or Defender signatures

```python
python intune_compliance.py --report --output compliance_report.csv
```

### `network_health.py`
Monitors network infrastructure health:
- DNS resolution tests across internal and external zones
- DHCP lease utilisation percentage per scope
- Always On VPN tunnel status and last-connected timestamp per user
- Outputs colour-coded health dashboard to terminal

```python
python network_health.py --check-all --alert-threshold 85
```

### `ticket_analytics.py`
Analyses helpdesk ticket data:
- Classifies repeat incidents by category (VPN, SharePoint access, Exchange, printer, hardware)
- Calculates SLA breach rate per category and per assignee
- Identifies top-10 recurring issues for knowledge base prioritisation

```python
python ticket_analytics.py --input sample_data/tickets.csv --report sla_report.html
```

### `system_health_dashboard.py`
Produces a unified daily health report:
- Combines AD audit, MDM compliance, network health, AV status, and patch status
- Outputs a single-page HTML report for IT manager review
- Supports email delivery via SMTP (configurable in `config.json`)

```python
python system_health_dashboard.py --output daily_report.html --email it-manager@opus2.com
```

## Sample Output

```
=== OPUS 2 IT OPS DAILY HEALTH REPORT — 2026-03-20 ===

ACTIVE DIRECTORY
  Total users:        342
  Stale accounts:       3  ⚠️  (>90 days inactive)
  Privileged accounts: 12  ✅

MDM COMPLIANCE (Intune)
  Compliant:          278  ✅
  Non-compliant:        9  ⚠️
  Unknown:              5  ⚠️
  Missing BitLocker:    2  ❌

NETWORK HEALTH
  DNS resolution:     OK   ✅
  DHCP utilisation:   67%  ✅
  VPN tunnels active:  89  ✅ (of 94 expected)
  VPN failures:         5  ⚠️

FRESHSERVICE TICKETS (last 24h)
  New:                 14
  Resolved:            11
  SLA breaches:         1  ⚠️
  Top category:   SharePoint access (4 tickets)

PATCH STATUS
  Pending critical:     0  ✅
  Pending non-critical: 7
  Last patched:    2026-03-18

AV STATUS
  Definitions current: 289/292  ✅
  Outdated endpoints:   3  ⚠️
```

## Installation

```bash
pip install -r requirements.txt
python system_health_dashboard.py
```

## Technologies

- **Python 3.11+** — core automation
- **PowerShell** — Windows AD and MDM integration hooks
- **pandas** — ticket data analysis and SLA calculations
- **tabulate** — terminal report formatting
- **jinja2** — HTML report generation
- **smtplib** — email delivery for daily reports

## Context

Built as a proof-of-concept demonstrating IT operations automation skills relevant to the Opus 2 IT Support Engineer role. Opus 2's legal proceedings platform requires consistent uptime and proactive monitoring — this toolkit models the daily operational workflows an IT Support Engineer would execute to maintain that standard.
