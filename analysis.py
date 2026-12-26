"""Fourth-party concentration and monitoring red flag review.

Simulated data only. Maps 180 simulated vendors to their subcontractors
(fourth parties), measures concentration behind shared subcontractors, and
stacks ongoing-monitoring red flags to focus enhanced monitoring.
Run: python3 analysis.py
"""
import json
import random
from collections import Counter

rng = random.Random(20261226)
N = 180

vendors = [{"vendor_id": f"TP-{i+1:03d}"} for i in range(N)]
rng.shuffle(vendors)

# Five shared subcontractors sit behind most of the portfolio.
shared = {"SUB-A": 64, "SUB-B": 28, "SUB-C": 20, "SUB-D": 15, "SUB-E": 10}
cursor = 0
for sub, count in shared.items():
    for v in vendors[cursor:cursor + count]:
        v["primary_subcontractor"] = sub
    cursor += count
for j, v in enumerate(vendors[cursor:]):
    v["primary_subcontractor"] = f"SUB-OWN-{j+1:02d}"

# Monitoring red flags: questionnaire overdue is the commonest early warning.
flag_counts = {"questionnaire_overdue": 38, "certification_expired": 29,
               "incident_reported": 18, "financial_deterioration": 8}
# 76 vendors carry at least one flag; 17 of them carry two or more.
flagged = vendors[:76]
multi = flagged[:17]
for v in vendors:
    v["red_flags"] = []
# Multi-flag vendors carry a mix; single-flag vendors carry the remainder.
multi_quota = {"questionnaire_overdue": 12, "certification_expired": 12,
               "incident_reported": 6, "financial_deterioration": 4}
multi_flags = [f for f, c in multi_quota.items() for _ in range(c)]
while True:
    rng.shuffle(multi_flags)
    pairs = [multi_flags[i:i + 2] for i in range(0, 34, 2)]
    if all(len(set(p)) == 2 for p in pairs):
        break
for v, pair in zip(multi, pairs):
    v["red_flags"] = list(pair)
single_flags = [f for f, c in flag_counts.items()
                for _ in range(c - multi_quota[f])]
rng.shuffle(single_flags)
for v, flag in zip(flagged[17:], single_flags):
    v["red_flags"] = [flag]
for v in vendors:
    v["monitoring"] = ("Enhanced" if len(v["red_flags"]) >= 2
                       else "Routine follow-up" if v["red_flags"] else "Standard cycle")

def pct(part, whole):
    return round(100 * part / whole, 1)

behind_shared = sum(v["primary_subcontractor"] in shared for v in vendors)
metrics = {
    "simulated_vendors": N,
    "vendors_behind_5_shared_subcontractors": behind_shared,
    "behind_shared_pct": pct(behind_shared, N),
    "largest_subcontractor": max(shared, key=shared.get),
    "vendors_behind_largest": max(shared.values()),
    "two_or_more_red_flags": sum(len(v["red_flags"]) >= 2 for v in vendors),
    "two_or_more_red_flags_pct": pct(sum(len(v["red_flags"]) >= 2 for v in vendors), N),
    "at_least_one_red_flag_pct": pct(sum(bool(v["red_flags"]) for v in vendors), N),
    "questionnaire_overdue_pct": pct(flag_counts["questionnaire_overdue"], N),
    "red_flag_mix": dict(Counter(f for v in vendors for f in v["red_flags"])),
}
assert metrics["behind_shared_pct"] == 76.1
assert metrics["vendors_behind_largest"] == 64
assert metrics["two_or_more_red_flags"] == 17
assert metrics["two_or_more_red_flags_pct"] == 9.4
assert metrics["at_least_one_red_flag_pct"] == 42.2
assert metrics["questionnaire_overdue_pct"] == 21.1
print(json.dumps(metrics, indent=2))
