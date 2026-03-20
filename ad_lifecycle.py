"""
Active Directory User Lifecycle Simulation
Opus 2 IT Ops Toolkit — Demonstrates AD management skills for IT Support Engineer role
"""
import argparse
import json
import csv
from datetime import datetime, timedelta
from typing import Optional

# Sample AD user data (simulates ldap3 / AD module output)
SAMPLE_USERS = [
    {"username": "n.cherukuri", "display_name": "Niveditha Cherukuri", "department": "IT", "ou": "OU=IT,DC=opus2,DC=com", "enabled": True, "last_logon": "2026-03-19", "groups": ["IT-Support", "VPN-Users", "O365-Licensed"]},
    {"username": "j.smith", "display_name": "John Smith", "department": "Legal", "ou": "OU=Legal,DC=opus2,DC=com", "enabled": True, "last_logon": "2026-01-10", "groups": ["Legal-Team", "O365-Licensed"]},
    {"username": "a.jones", "display_name": "Alice Jones", "department": "Finance", "ou": "OU=Finance,DC=opus2,DC=com", "enabled": False, "last_logon": "2025-10-15", "groups": ["Finance-Users"]},
]

DEPT_GROUPS = {
    "Legal": ["Legal-Team", "O365-Licensed", "SharePoint-Legal"],
    "Finance": ["Finance-Users", "O365-Licensed"],
    "IT": ["IT-Support", "VPN-Users", "O365-Licensed", "Admin-Local"],
    "Operations": ["Ops-Team", "O365-Licensed"],
}


def action_joiner(username: str, department: str, manager: Optional[str] = None) -> dict:
    """Simulate creating a new AD user account (joiner workflow)."""
    groups = DEPT_GROUPS.get(department, ["O365-Licensed"])
    result = {
        "action": "JOINER",
        "username": username,
        "department": department,
        "ou": f"OU={department},DC=opus2,DC=com",
        "enabled": True,
        "groups_assigned": groups,
        "mailbox_enabled": True,
        "intune_enrolment_triggered": True,
        "vpn_access": "VPN-Users" in groups,
        "manager": manager or "it-support@opus2.com",
        "timestamp": datetime.now().isoformat(),
    }
    print(f"[JOINER] Created account: {username}")
    for g in groups:
        print(f"  ✓ Added to group: {g}")
    print(f"  ✓ Mailbox enabled")
    print(f"  ✓ Intune MDM enrolment triggered")
    return result


def action_mover(username: str, new_department: str) -> dict:
    """Simulate moving a user to a new department (mover workflow)."""
    old_user = next((u for u in SAMPLE_USERS if u["username"] == username), None)
    if not old_user:
        print(f"[MOVER] User not found: {username}")
        return {"error": "User not found"}

    old_groups = old_user["groups"]
    new_groups = DEPT_GROUPS.get(new_department, ["O365-Licensed"])
    groups_added = [g for g in new_groups if g not in old_groups]
    groups_removed = [g for g in old_groups if g not in new_groups and "O365-Licensed" not in g]

    result = {
        "action": "MOVER",
        "username": username,
        "old_department": old_user["department"],
        "new_department": new_department,
        "new_ou": f"OU={new_department},DC=opus2,DC=com",
        "groups_added": groups_added,
        "groups_removed": groups_removed,
        "timestamp": datetime.now().isoformat(),
    }
    print(f"[MOVER] Moved {username}: {old_user['department']} → {new_department}")
    for g in groups_added:
        print(f"  ✓ Added to group: {g}")
    for g in groups_removed:
        print(f"  ✗ Removed from group: {g}")
    return result


def action_leaver(username: str) -> dict:
    """Simulate disabling a leaver account."""
    result = {
        "action": "LEAVER",
        "username": username,
        "account_disabled": True,
        "groups_removed": ["All active groups"],
        "mailbox_archived": True,
        "licences_revoked": ["O365-E3"],
        "moved_to_ou": "OU=Leavers,DC=opus2,DC=com",
        "manager_notified": True,
        "hr_ticket_created": True,
        "timestamp": datetime.now().isoformat(),
    }
    print(f"[LEAVER] Processed leaver: {username}")
    print(f"  ✓ Account disabled")
    print(f"  ✓ Mailbox archived (30-day retention)")
    print(f"  ✓ O365 licences revoked")
    print(f"  ✓ Moved to OU=Leavers")
    print(f"  ✓ Manager notified")
    return result


def action_audit(stale_days: int = 90) -> None:
    """Identify stale and high-risk AD accounts."""
    cutoff = datetime.now() - timedelta(days=stale_days)
    print(f"\n=== AD ACCOUNT AUDIT (stale threshold: {stale_days} days) ===\n")
    stale = []
    for user in SAMPLE_USERS:
        last_logon = datetime.strptime(user["last_logon"], "%Y-%m-%d")
        if last_logon < cutoff:
            stale.append(user)
            status = "DISABLED" if not user["enabled"] else "ENABLED ⚠️"
            print(f"  [{status}] {user['display_name']} ({user['username']}) — last logon: {user['last_logon']}")

    print(f"\nTotal users:         {len(SAMPLE_USERS)}")
    print(f"Stale accounts:      {len(stale)}")
    print(f"Recommended action:  Review and disable stale enabled accounts")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AD User Lifecycle Manager")
    parser.add_argument("--action", choices=["joiner", "mover", "leaver", "audit"], required=True)
    parser.add_argument("--user", help="Username (samAccountName)")
    parser.add_argument("--department", help="Department name")
    parser.add_argument("--manager", help="Manager username")
    parser.add_argument("--stale-days", type=int, default=90)
    args = parser.parse_args()

    if args.action == "joiner":
        action_joiner(args.user or "new.user", args.department or "IT", args.manager)
    elif args.action == "mover":
        action_mover(args.user or "j.smith", args.department or "Finance")
    elif args.action == "leaver":
        action_leaver(args.user or "j.smith")
    elif args.action == "audit":
        action_audit(args.stale_days)
