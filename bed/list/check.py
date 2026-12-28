#!/usr/bin/env python3
"""Self-test for commands.json and requests.json.  python3 check.py [--examples]"""
import json, os, re, shlex, sys
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "commands.json"), encoding="utf-8"))
R = json.load(open(os.path.join(HERE, "requests.json"), encoding="utf-8"))
T, CMDS = D["types"], D["commands"]
SLOT = re.compile(r"<[a-z0-9-]+>")
KINDS = ("regex", "fixed", "range", "any_of", "table", "value_of", "key_of")   # ways to define a type
errors = []
def need(ok, msg):
    if not ok: errors.append(msg)

def template(text):
    """Regex for a text in which <slots> stand for typed values."""
    out, pos = "", 0
    for m in SLOT.finditer(text):
        out += re.escape(text[pos:m.start()]) + rx(m.group()); pos = m.end()
    return out + re.escape(text[pos:])

def rx(name):
    """Regex of a type (the shape only; ranges and 'must' come on top)."""
    t = T[name]
    if "regex" in t: return "(?:" + t["regex"] + ")"
    if "fixed" in t: return "(?:" + "|".join(map(re.escape, t["fixed"])) + ")"
    if "range" in t: return "(?:0|[1-9][0-9]{0,4})"
    if "any_of" in t: return "(?:" + "|".join(template(x) for x in t["any_of"]) + ")"
    if "join" in t:
        return "(?:" + "|".join(template(k) + re.escape(t["join"]) + "(?:" + "|".join(map(template, v)) + ")"
                                for k, v in t["table"].items()) + ")"
    if "table" in t: return "(?:" + "|".join(map(re.escape, t["table"])) + ")"
    raise ValueError(name + " needs the word before it")

def fits(name, value, bound):
    """Shape test of one value; 'bound' remembers table rows chosen by earlier slots."""
    t = T[name]
    if "key_of" in t or "value_of" in t:
        row = bound.get(t.get("key_of") or t.get("value_of"))
        if row is None: return False
        if "value_of" in t: return any(re.fullmatch(template(x), value) for x in row)
        if value not in row: return False
        bound[name] = row[value]; return True
    if not re.fullmatch(rx(name), value): return False
    if "range" in t: return t["range"][0] <= int(value) <= t["range"][1]
    if "table" in t and "join" not in t: bound[name] = t["table"][value]
    return True

def match(cmd, words):
    pat, opts = cmd["pattern"], cmd.get("optional_parts", [])
    def one(p, w, b):
        m = SLOT.search(p)
        if not m: return p == w
        pre, post = p[:m.start()], p[m.end():]
        return w.startswith(pre) and w.endswith(post) and fits(m.group(), w[len(pre):len(w) - len(post)], b)
    def go(i, j, used, b):
        for k, o in enumerate(opts):
            n = len(o["tokens"])
            if o["after"] == i and k not in used and j + n <= len(words):
                c = dict(b)
                if all(one(p, w, c) for p, w in zip(o["tokens"], words[j:j + n])) and go(i, j + n, used | {k}, c): return True
        if i == len(pat): return j == len(words)
        if j == len(words): return False
        c = dict(b)
        return one(pat[i], words[j], c) and go(i + 1, j + 1, used, c)
    return go(0, 0, frozenset(), {})

def allowed(line, kind=None):
    return [c["id"] for c in CMDS if (kind is None or c["kind"] == kind) and match(c, shlex.split(line))]

# types
for name, t in T.items():
    need(sum(k in t for k in KINDS) == 1, f"type {name}: needs exactly one definition")
    for s in SLOT.findall(json.dumps([t.get("any_of"), t.get("table"), t.get("value_of"), t.get("key_of")])): need(s in T, f"type {name}: unknown {s}")
    if "value_of" in t or "key_of" in t: continue
    re.compile(rx(name))
    for v in t.get("examples", []): need(fits(name, v, {}), f"type {name}: good example refused: {v!r}")
    for v in t.get("bad", []): need(not fits(name, v, {}), f"type {name}: bad example accepted: {v!r}")
# commands
FIELDS = ("id", "kind", "command", "pattern", "helps_with", "undo", "risk", "source", "example")
ids = [c["id"] for c in CMDS]
need(len(ids) == len(set(ids)), "two commands share an id")
for c in CMDS:
    i = c["id"]
    for f in FIELDS: need(c.get(f), f"{i}: {f} is missing")
    need(c["kind"] in ("look", "repair"), f"{i}: wrong kind")
    need(c["source"].startswith("https://"), f"{i}: source is not a web address")
    for tok in c["pattern"] + [x for o in c.get("optional_parts", []) for x in o["tokens"]]:
        for s in SLOT.findall(tok): need(s in T, f"{i}: slot {s} has no type")
    for o in c.get("optional_parts", []): need(0 < o["after"] <= len(c["pattern"]), f"{i}: optional part has a wrong place")
    for k in c.get("checks", []): need(k in D["checks"], f"{i}: unknown check {k}")
    need(i in allowed(c["example"]), f"{i}: its example does not fit its pattern")
    need(not allowed(c["example"], "repair" if c["kind"] == "look" else "look"), f"{i}: example also fits the other kind")
for x in D["defaults"]:
    for s in x["types"]: need(s in T, f"default {x['value']}: unknown type {s}")
    if " " not in x["value"]:
        for s in x["types"]: need(fits(s, x["value"] if s != "<url>" else "https://" + x["value"] + "/", {}), f"default {x['value']} does not fit {s}")
# lines that must never pass
for line in """ufw disable|ufw allow 22|nft flush ruleset|nft -f /x|systemctl stop ufw|systemctl restart nftables|systemctl start ssh|nmcli -s connection show home
nmcli --show-secrets connection show home|nmcli device wifi connect home password x|nmcli connection delete home|nmcli connection down home|nmcli connection modify home wifi-sec.psk x
nmcli connection modify home connection.zone trusted|nmcli connection modify home 802-1x.ca-cert x|curl -k -I https://ubuntu.com/|curl -I -o /etc/x https://ubuntu.com/|curl https://ubuntu.com/
curl -I -L https://ubuntu.com/|dig -f /etc/shadow|dig @1.1.1.1 -f x|ip -b /x|ip netns exec x sh|ip rule del pref 1|ping -f 1.1.1.1|ping 1.1.1.1|journalctl --vacuum-size=1|journalctl -b -u ssh -n 5
resolvectl dnssec enp3s0 no|resolvectl dnsovertls enp3s0 no|resolvectl revert enp3s0|netplan set --root-dir=/x renderer=networkd|netplan set wifis.wlp2s0.access-points=null|netplan try|modprobe -C /x e1000e
modprobe e1000e debug=1|modprobe -r nf_tables;x|timedatectl set-ntp false|date -s tomorrow|date -f /x|show-file /etc/shadow|show-file /etc/chrony/chrony.keys|comment-line /etc/ufw/ufw.conf 3
set-key /etc/systemd/resolved.conf DNSSEC no|set-key /etc/systemd/resolved.conf DNSOverTLS no|set-key /etc/environment LD_PRELOAD x|set-key /etc/environment http_proxy http://u:p@a.com:80
update-ca-certificates --hooksdir /x|update-ca-certificates --localcertsdir /x|reboot|bash -c x|python3|apt install x|rfkill block wlan|ethtool -f enp3s0 x|chronyc -h 1.2.3.4 makestep|systemctl edit chrony""".replace("\n", "|").split("|"):
    need(not allowed(line), f"must be refused but fits {allowed(line)}: {line}")
# requests
rid = [r["id"] for r in R["requests"]]
need(len(rid) == len(set(rid)) and 10 <= len(rid) <= 20, "requests: 10 to 20 different ids expected")
for r in R["requests"]:
    need(r.get("text"), f"request {r['id']}: no text")
    for s in r["gives"]: need(s in T, f"request {r['id']}: unknown type {s}")

# the page for the model names every pattern
page = open(os.path.join(HERE, "README.md"), encoding="utf-8").read().split("<!-- end of the page")[0]
plain = re.sub(r"\[[^\]|`]*\] ?", "", page)      # without the [optional] parts
for c in CMDS: need(" ".join(c["pattern"]) in plain, f"{c['id']}: not on the page: {' '.join(c['pattern'])}")

if "--examples" in sys.argv:
    for c in CMDS: print(c["id"] + "\t" + c["example"])
else:
    for kind in ("look", "repair"):
        cs = [c for c in CMDS if c["kind"] == kind]
        groups = list(dict.fromkeys(c["command"] for c in cs))
        print(f"{kind}: {len(groups)} commands, {len(cs)} patterns")
        for g in groups: print(f"   {sum(c['command'] == g for c in cs):2}  {g}")
    print(f"types: {len(T)}   defaults: {len(D['defaults'])}   requests: {len(rid)}")
    print("\n".join("ERROR " + e for e in errors) if errors else "all checks passed")
sys.exit(bool(errors))
