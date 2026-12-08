#!/usr/bin/env python3
"""Render a converge page: check the data file, then fill it into assets/template.html.

Usage: python3 render.py DATA.json OUT.html
       python3 render.py --check DATA.json

The data format is described in references/data-format.md. Problems that would
draw a wrong page (unknown ids, bad statuses, a dependency cycle) stop the render;
the page is written only when the data passes.
"""
import json
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "template.html"
STATUSES = {"ok", "wip", "risk", "neu"}
ROLES = {"main", "branch", "ended"}
PROVENANCE = {"said", "doc", "guess"}


def check(data):
    errors, notes = [], []

    def need(obj, key, where):
        if not obj.get(key):
            errors.append(f"{where}: missing {key}")

    need(data, "title", "page")
    if data.get("lang", "zh") not in ("zh", "en"):
        errors.append("page: lang must be zh or en")
    phases = data.get("phases") or []
    if not phases:
        errors.append("page: no phases")
    phase_ids, topic_ids = set(), set()
    total = 0
    for p in phases:
        where = f"phase {p.get('id', '?')}"
        for key in ("id", "title", "when"):
            need(p, key, where)
        if p.get("id") in phase_ids:
            errors.append(f"{where}: duplicate id")
        phase_ids.add(p.get("id"))
        if p.get("role") not in ROLES:
            errors.append(f"{where}: role must be one of {sorted(ROLES)}")
        if not isinstance(p.get("messages"), int) or p["messages"] < 1:
            errors.append(f"{where}: messages must be a positive integer")
        else:
            total += p["messages"]
        outcome = p.get("outcome") or {}
        if outcome.get("status") not in STATUSES or not outcome.get("text"):
            errors.append(f"{where}: outcome needs status ({sorted(STATUSES)}) and text")
        if not p.get("topics"):
            errors.append(f"{where}: no topics")
        for t in p.get("topics") or []:
            tw = f"topic {t.get('id', '?')}"
            need(t, "id", tw)
            need(t, "name", tw)
            if t.get("id") in topic_ids:
                errors.append(f"{tw}: duplicate id")
            topic_ids.add(t.get("id"))
            result = t.get("result") or {}
            if result.get("status") not in STATUSES or not result.get("text"):
                errors.append(f"{tw}: result needs status ({sorted(STATUSES)}) and text")

    blocks = data.get("blocks") or []
    block_ids = set()
    for b in blocks:
        bw = f"block {b.get('id', '?')}"
        need(b, "id", bw)
        need(b, "title", bw)
        if b.get("id") in block_ids:
            errors.append(f"{bw}: duplicate id")
        block_ids.add(b.get("id"))
        for tid in b.get("from") or []:
            if tid not in topic_ids:
                errors.append(f"{bw}: from names unknown topic {tid}")
        if b.get("alone_provenance") and b["alone_provenance"] not in PROVENANCE:
            errors.append(f"{bw}: alone_provenance must be one of {sorted(PROVENANCE)}")
        if not b.get("from"):
            notes.append(f"{bw}: no source topics; say which topics it settles")

    succ = {bid: [] for bid in block_ids}
    for i, link in enumerate(data.get("links") or []):
        lw = f"link {link.get('from', '?')}->{link.get('to', '?')}"
        for end in ("from", "to"):
            if link.get(end) not in block_ids:
                errors.append(f"{lw}: {end} is not a block id")
        if link.get("provenance") not in PROVENANCE:
            errors.append(f"{lw}: provenance must be one of {sorted(PROVENANCE)}")
        need(link, "reason", lw)
        if link.get("topic") and link["topic"] not in topic_ids:
            errors.append(f"{lw}: topic {link['topic']} is unknown")
        if not link.get("evidence"):
            notes.append(f"{lw}: no evidence; the hover text will be empty")
        if link.get("from") in succ and link.get("to") in block_ids:
            succ[link["from"]].append(link["to"])

    state = {}

    def visit(node, path):
        state[node] = 1
        for nxt in succ.get(node, []):
            if state.get(nxt) == 1:
                errors.append("links: dependency cycle " + " -> ".join(path + [nxt]))
            elif not state.get(nxt):
                visit(nxt, path + [nxt])
        state[node] = 2

    for node in succ:
        if not state.get(node):
            visit(node, [node])

    guesses = [l for l in data.get("links") or [] if l.get("provenance") == "guess"]
    notes.append(f"{len(phases)} phases, {len(topic_ids)} topics, {total} messages, "
                 f"{len(blocks)} blocks, {len(data.get('links') or [])} links ({len(guesses)} inferred)")
    return errors, notes


def main(argv):
    only_check = "--check" in argv
    args = [a for a in argv if a != "--check"]
    if len(args) != (1 if only_check else 2):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    data = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    errors, notes = check(data)
    for n in notes:
        print("note:", n)
    for e in errors:
        print("error:", e, file=sys.stderr)
    if errors:
        return 1
    if only_check:
        return 0
    payload = json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/")
    page = TEMPLATE.read_text(encoding="utf-8").replace("__CONVERGE_DATA__", payload, 1)
    out = Path(args[1])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print("wrote", out.resolve())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
