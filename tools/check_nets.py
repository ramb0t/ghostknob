#!/usr/bin/env python3
"""Check a KiCad XML netlist against tools/expected_nets.json, pin by pin.

Usage: check_nets.py <netlist.xml> [expected.json]
  kicad-cli sch export netlist --format kicadxml -o net.xml hardware/ghostknob.kicad_sch

The JSON lists, per sheet, groups of pins that must share a net. The group names
are only labels: the check is on pins, not on net names. For every group, the
pins on that net (among the parts that sheet's entry mentions) must equal the
group exactly, so a pin that moved, a net that merged with another and a part
pin that is not listed all fail. Groups named NC:* must be single unconnected
pins. U1's pins are only checked where they are listed.

After an intended change to the schematic, edit the JSON in the same commit.
"""
import json
import sys
from pathlib import Path
import xml.etree.ElementTree as ET

net_of, members = {}, {}
for net in ET.parse(sys.argv[1]).getroot().iter("net"):
    name = net.get("name")
    for node in net.findall("node"):
        key = f"{node.get('ref')}.{node.get('pin')}"
        net_of[key] = name
        members.setdefault(name, set()).add(key)

expected = json.load(open(sys.argv[2] if len(sys.argv) > 2 else Path(__file__).with_name("expected_nets.json")))
bad = 0
for sheet, nets in expected.items():
    known = {p for pins in nets.values() for p in pins}
    refs = {p.split(".")[0] for p in known}
    for name, pins in nets.items():
        want = set(pins)
        missing = [p for p in want if p not in net_of]
        if missing:
            print(f"FAIL {sheet}/{name}: pins absent from netlist: {missing}")
            bad += 1
            continue
        actual_names = {net_of[p] for p in want}
        if name.startswith("NC:"):
            ok = all(n.startswith("unconnected-") for n in actual_names)
            got = actual_names
        else:
            got = set()
            for n in actual_names:
                got |= {m for m in members[n] if m.split(".")[0] in refs}
            ok = len(actual_names) == 1 and got == want
        if not ok:
            print(f"FAIL {sheet}/{name}: nets {sorted(actual_names)}")
            print(f"     want {sorted(want)}")
            print(f"     got  {sorted(got)}")
            bad += 1
        else:
            print(f"ok   {sheet}/{name:14} -> {sorted(actual_names)[0]:28} {len(want)} pins")
    # every pin of every part on this sheet must be accounted for
    stray = sorted(p for p in net_of if p.split(".")[0] in refs and p not in known and not p.startswith("U1."))
    if stray:
        print(f"FAIL {sheet}: pins not in the expected data: {stray}")
        bad += 1
print("ALL NETS OK" if not bad else f"{bad} FAILURES")
sys.exit(1 if bad else 0)
