"""
System Health Dashboard — Daily IT Ops Report
Opus 2 IT Ops Toolkit — Aggregated health report for Windows/AAD/MDM/Network/Tickets
"""
from datetime import datetime
import random

# ─── Simulated data ───────────────────────────────────────────────────────────

def get_ad_summary():
    return {
        "total_users": 342,
        "stale_accounts": 3,
        "privileged_accounts": 12,
        "disabled_accounts": 28,
    }

def get_intune_compliance():
    return {
        "compliant": 278,
        "non_compliant": 9,
        "unknown": 5,
        "missing_bitlocker": 2,
        "outdated_os": 4,
    }

def get_network_health():
    return {
        "dns_ok": True,
        "dhcp_utilisation_pct": 67,
        "vpn_tunnels_active": 89,
        "vpn_tunnels_expected": 94,
        "vpn_failures": 5,
    }

def get_ticket_summary():
    return {
        "new_tickets": 14,
        "resolved": 11,
        "sla_breaches": 1,
        "top_category": "SharePoint access",
        "top_category_count": 4,
    }

def get_patch_status():
    return {
        "pending_critical": 0,
        "pending_non_critical": 7,
        "last_patched": "2026-03-18",
    }

def get_av_status():
    total = 292
    current = 289
    return {
        "total_endpoints": total,
        "definitions_current": current,
        "outdated": total - current,
    }

# ─── Report renderer ──────────────────────────────────────────────────────────

def render_report():
    now = datetime.now().strftime("%Y-%m-%d")
    ad = get_ad_summary()
    mdm = get_intune_compliance()
    net = get_network_health()
    tickets = get_ticket_summary()
    patches = get_patch_status()
    av = get_av_status()

    def ok(val, warn_fn=None):
        if warn_fn and warn_fn(val):
            return "[WARN]"
        return "[OK]"

    lines = [
        f"=== OPUS 2 IT OPS DAILY HEALTH REPORT — {now} ===\n",
        "ACTIVE DIRECTORY",
        f"  Total users:        {ad['total_users']}",
        f"  Stale accounts:      {ad['stale_accounts']}  {ok(ad['stale_accounts'], lambda x: x > 0)}  (>90 days inactive)",
        f"  Privileged accounts: {ad['privileged_accounts']}  ✅\n",
        "MDM COMPLIANCE (Intune)",
        f"  Compliant:          {mdm['compliant']}  ✅",
        f"  Non-compliant:       {mdm['non_compliant']}  {ok(mdm['non_compliant'], lambda x: x > 0)}",
        f"  Unknown:             {mdm['unknown']}  {ok(mdm['unknown'], lambda x: x > 0)}",
        f"  Missing BitLocker:   {mdm['missing_bitlocker']}  {'[FAIL]' if mdm['missing_bitlocker'] > 0 else '[OK] '}\n",
        "NETWORK HEALTH",
        f"  DNS resolution:     {'OK   [OK]' if net['dns_ok'] else 'FAIL [FAIL]'}",
        f"  DHCP utilisation:   {net['dhcp_utilisation_pct']}%  {ok(net['dhcp_utilisation_pct'], lambda x: x > 80)}",
        f"  VPN tunnels active: {net['vpn_tunnels_active']}  ✅ (of {net['vpn_tunnels_expected']} expected)",
        f"  VPN failures:        {net['vpn_failures']}  {ok(net['vpn_failures'], lambda x: x > 0)}\n",
        "FRESHSERVICE TICKETS (last 24h)",
        f"  New:                {tickets['new_tickets']}",
        f"  Resolved:           {tickets['resolved']}",
        f"  SLA breaches:        {tickets['sla_breaches']}  {ok(tickets['sla_breaches'], lambda x: x > 0)}",
        f"  Top category:   {tickets['top_category']} ({tickets['top_category_count']} tickets)\n",
        "PATCH STATUS",
        f"  Pending critical:    {patches['pending_critical']}  {'[OK]' if patches['pending_critical'] == 0 else '[FAIL]'}",
        f"  Pending non-critical:{patches['pending_non_critical']}",
        f"  Last patched:    {patches['last_patched']}\n",
        "AV STATUS",
        f"  Definitions current: {av['definitions_current']}/{av['total_endpoints']}  ✅",
        f"  Outdated endpoints:  {av['outdated']}  {ok(av['outdated'], lambda x: x > 0)}",
    ]

    report = "\n".join(lines)
    print(report)
    return report


if __name__ == "__main__":
    render_report()
