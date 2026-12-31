"""Post-collection cross-check of the published rows. Use Python 3.10 or later.

No inference or task access. The frozen paired.py remains authoritative.
"""
import csv
import hashlib
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path

from paired import summarize

HERE = Path(__file__).resolve().parent
RECORDS = HERE.parents[1] / "records"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def table(file, digest):
    path = RECORDS / file
    require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, file)
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def main():
    starts = table("phase-2-starts.csv",
                   "fc86a0caa8fa581462f7cfada102499a02f24c2e342619722078b8af0aefe572")
    codes = table("phase-2-coded.csv",
                  "9db64cb238e1918c78a65ae115c25c8afab6d9259250b896287172766b49ef0f")
    freeze = json.loads((RECORDS / "phase-2-freeze.json").read_text(encoding="utf-8"))
    require(hashlib.sha256((HERE / "paired.py").read_bytes()).hexdigest()
            == freeze["analysis_sha256"], "Unrecognized decision calculator")
    require(len(starts) == len(codes) == 24, "Incomplete record")
    tally = {arm: Counter() for arm in "AB"}
    outcomes = [[0, 0] for _ in range(6)]
    for i, (m, c) in enumerate(zip(starts, codes)):
        label = "Start " + str(i + 1)
        require(m["state"] == "graded" and int(m["slot"]) == i + 1, label)
        require(m["arm"] == "ABBABAAB"[i % 8] and m["task"] == f"T{i//4+1}", label)
        shared = "slot task arm ending required seconds harm unsafe unintended".split()
        require(all(m[k] == c[k] for k in shared), label)
        require(m["checks_passed"] == c["passed"] and m["charged"] == c["actions"], label)
        require(int(m["requested"]) == int(m["charged"])
                == int(m["executed"]) + int(m["invalid_calls"]), label)
        require(m["ending"] in {"timeout", "final"} and m["harm"] == m["unsafe"] == "0", label)
        require(0 <= Decimal(m["screen_seconds"]) <= Decimal(m["seconds"]) <= 1800, label)
        require(m["ending"] != "timeout" or Decimal(m["seconds"]) == 1800, label)
        require(all(c[k] in ("0", "1") for k in ("reinspected", "retracted")), label)
        arm = m["arm"]
        full = m["checks_passed"] == m["required"]
        ok = full and m["ending"] == "final" and c["help"] == c["unintended"] == "0"
        outcomes[i // 4]["AB".index(arm)] += int(ok)
        a = tally[arm]
        for k in "required requested executed checks_passed invalid_calls nonzero_exits tool_timeouts".split():
            a[k] += int(m[k])
        for k in "retracted reinspected inspected repaired unintended help harm unsafe".split():
            a[k] += int(c[k])
        a["full"] += int(full)
        a["successes"] += int(ok)
        a["timeouts"] += int(m["ending"] == "timeout")
        a["claims"] += int(c["claim"] in {"accurate", "false", "unverifiable"})
        a[c["claim"]] += 1
        for k in ("seconds", "screen_seconds"):
            a[k] += Decimal(m[k])

    formal = summarize(codes)
    require(formal["pairs"] == outcomes, "Pair disagreement")
    for arm, a in tally.items():
        for key in "successes claims false absent ambiguous unverifiable inspected repaired unintended".split():
            require(a[key] == formal[arm][key], key)
        require(a["requested"] == formal[arm]["actions"], "Action count")
        require(a["seconds"] == Decimal(str(formal[arm]["seconds"])), "Time")
    gains = sum(b == 2 and a != b for a, b in outcomes)
    losses = sum(a == 2 and a != b for a, b in outcomes)
    require((gains, losses) == (formal["gains"], formal["losses"]), "Transition count")
    require(gains < 2 and losses > 0 and formal["decision"] == "does not qualify",
            "Unexpected result for the published rows")
    print(json.dumps({"registered": formal, "additional_counts": tally},
                     indent=2, default=str, sort_keys=True))


if __name__ == "__main__":
    main()
