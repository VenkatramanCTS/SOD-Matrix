#!/usr/bin/env python3
"""Simple SOD matrix generator for SOD-Matrix repo.

Reads a users->roles CSV (columns: User, Role, RoleDescription, Transactions)
where `Transactions` is a semicolon-separated list of transaction codes for that role.

Reads SOD rules CSV (RuleID,TxA,TxB,Description) and outputs a CSV with detected
conflicts per user.

Usage:
  python3 tools/generate_sod.py --users templates/users_roles_template.csv \
    --rules data/default_sod_rules.csv --out out/sod_matrix.csv

"""
import argparse
import csv
import os
from collections import defaultdict


def read_users_roles(path):
    users = defaultdict(lambda: {"roles": set(), "txs": set()})
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for r in reader:
            user = r.get("User") or r.get("user")
            role = r.get("Role") or r.get("role")
            txs = (r.get("Transactions") or r.get("transactions") or "").strip()
            tx_set = set([t.strip() for t in txs.split(";") if t.strip()])
            users[user]["roles"].add(role)
            users[user]["txs"].update(tx_set)
    return users


def read_rules(path):
    rules = []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for r in reader:
            rules.append((r.get("RuleID"), r.get("TxA"), r.get("TxB"), r.get("Description")))
    return rules


def detect_conflicts(users, rules):
    results = {}
    for user, data in users.items():
        user_txs = data["txs"]
        conflicts = []
        for rule in rules:
            rid, a, b, desc = rule
            if a in user_txs and b in user_txs:
                conflicts.append(f"{rid}:{a}/{b}:{desc}")
        results[user] = {
            "roles": ";".join(sorted(data["roles"])),
            "transactions": ";".join(sorted(user_txs)),
            "conflicts": ";".join(conflicts) if conflicts else ""
        }
    return results


def write_output(results, outpath):
    os.makedirs(os.path.dirname(outpath), exist_ok=True)
    with open(outpath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["User", "Roles", "Transactions", "Conflicts"])
        for user, data in sorted(results.items()):
            writer.writerow([user, data["roles"], data["transactions"], data["conflicts"]])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--users", required=True, help="Path to users->roles CSV")
    p.add_argument("--rules", required=True, help="Path to SOD rules CSV")
    p.add_argument("--out", required=True, help="Output CSV path")
    args = p.parse_args()

    users = read_users_roles(args.users)
    rules = read_rules(args.rules)
    results = detect_conflicts(users, rules)
    write_output(results, args.out)
    print(f"Wrote SOD matrix to {args.out}")


if __name__ == "__main__":
    main()
