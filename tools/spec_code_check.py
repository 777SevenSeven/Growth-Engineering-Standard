#!/usr/bin/env python3
"""spec_code_check.py — cross-check an event-specification.yaml against source code.

Detects the two drift directions that silently break analytics:

  * spec -> code : events documented as implemented but with no firing call
                  site in the scanned sources (documented-not-implemented)
  * code -> spec : event names fired in code but absent from the spec
                  (implemented-not-documented)

Extraction is heuristic: it looks for known instrumentation call shapes
(trackEvent('x'), telemetryTrack('x'), track('x'), { name: 'x' } in event
payloads). Tune with --pattern when a product uses a different convention.
The spec remains the source of truth — this tool only checks name coverage,
not payload shapes or transport correctness (see /telemetry-audit for that).

Usage:
    python tools/spec_code_check.py \
        --spec examples/devtools-enabler/event-specification.yaml \
        --source ../DevToolsEnabler-audit

Exit codes: 0 = clean, 1 = drift found, 2 = usage/IO error.
"""

import argparse
import json
import os
import re
import sys

try:
    import yaml
except ImportError:
    sys.stderr.write("error: PyYAML required (pip install pyyaml)\n")
    sys.exit(2)

# Default call-shape patterns. Each must have exactly one capture group
# holding the event name. Add product-specific shapes via --pattern.
DEFAULT_PATTERNS = [
    r"""trackEvent\(\s*['"]([a-z][a-z0-9_]{2,})['"]""",
    r"""telemetryTrack\(\s*['"]([a-z][a-z0-9_]{2,})['"]""",
    r"""(?<![A-Za-z0-9_.$])track\(\s*['"]([a-z][a-z0-9_]{2,})['"]""",
    r"""['"]name['"]\s*:\s*['"]([a-z][a-z0-9_]{2,})['"]""",
    r"""\ben\s*=\s*['"]([a-z][a-z0-9_]{2,})['"]""",
]

SOURCE_EXTENSIONS = {".js", ".mjs", ".cjs", ".ts", ".jsx", ".tsx"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", "test-results", "__pycache__"}

# Any snake_case string literal — used only as a weak "referenced" signal for
# the spec->code direction (catches ternaries like
# telemetryTrack(cond ? 'a' : 'b') that call-shape regexes miss).
LITERAL_RE = re.compile(r"""['"]([a-z][a-z0-9]+(?:_[a-z0-9]+)+)['"]""")


def load_spec(path):
    with open(path, "r", encoding="utf-8") as f:
        spec = yaml.safe_load(f)
    events = {}
    for e in spec.get("events") or []:
        events[e["name"]] = {
            "category": e.get("category", "?"),
            "status": e.get("status", "planned"),
            "section": "events",
        }
    planned = {}
    for e in spec.get("planned_events") or []:
        planned[e["name"]] = {"category": e.get("category", "?"), "section": "planned_events"}
    return events, planned


def scan_sources(source, patterns):
    """Return ({event_name: [file:line, ...]}, {literal_name: count}).

    `fired` comes from instrumentation call shapes; `literals` collects every
    snake_case quoted string (weak reference signal, used only to avoid
    false "missing" reports for non-literal call sites).
    """
    fired = {}
    literals = {}
    regexes = [re.compile(p) for p in patterns]
    for root, dirs, files in os.walk(source):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fn in files:
            if os.path.splitext(fn)[1] not in SOURCE_EXTENSIONS:
                continue
            path = os.path.join(root, fn)
            try:
                with open(path, "r", encoding="utf-8", errors="replace") as f:
                    for lineno, line in enumerate(f, 1):
                        for rx in regexes:
                            for m in rx.finditer(line):
                                name = m.group(1)
                                # filter obvious non-event identifiers
                                if name.startswith(("get", "set", "on", "is", "has")) and "_" not in name:
                                    continue
                                fired.setdefault(name, []).append(f"{path}:{lineno}")
                        for m in LITERAL_RE.finditer(line):
                            literals[m.group(1)] = literals.get(m.group(1), 0) + 1
            except OSError:
                continue
    return fired, literals


def main():
    ap = argparse.ArgumentParser(description="Cross-check event spec vs. source code")
    ap.add_argument("--spec", required=True, help="path to event-specification.yaml")
    ap.add_argument("--source", required=True, help="source directory to scan")
    ap.add_argument("--pattern", action="append", default=[],
                    help="extra regex with one capture group for event names (repeatable)")
    ap.add_argument("--json", action="store_true", help="emit JSON report")
    ap.add_argument("--warn-only", action="store_true", help="never exit non-zero on drift")
    args = ap.parse_args()

    if not os.path.isfile(args.spec):
        sys.stderr.write(f"error: spec not found: {args.spec}\n")
        return 2
    if not os.path.isdir(args.source):
        sys.stderr.write(f"error: source dir not found: {args.source}\n")
        return 2

    spec_events, planned = load_spec(args.spec)
    patterns = DEFAULT_PATTERNS + args.pattern
    code_events, literals = scan_sources(args.source, patterns)

    implemented = {n: v for n, v in spec_events.items() if v["status"] not in ("planned", "deprecated")}
    # spec->code: a spec event counts as present if it has a call site OR is
    # referenced as a literal anywhere (ternary/dispatch indirections).
    missing_in_code = sorted(
        n for n in implemented if n not in code_events and n not in literals
    )
    undocumented = sorted(n for n in code_events if n not in spec_events and n not in planned)
    matched = sorted(n for n in implemented if n in code_events or n in literals)

    report = {
        "spec": os.path.abspath(args.spec),
        "source": os.path.abspath(args.source),
        "summary": {
            "spec_events": len(spec_events),
            "planned_events": len(planned),
            "code_events_found": len(code_events),
            "matched": len(matched),
            "missing_in_code": len(missing_in_code),
            "undocumented_in_code": len(undocumented),
        },
        "matched": matched,
        "missing_in_code": missing_in_code,
        "undocumented_in_code": {n: code_events[n][:3] for n in undocumented},
        "planned_not_implemented": sorted(planned),
    }

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        s = report["summary"]
        print(f"spec<->code check: {s['spec_events']} spec events, "
              f"{s['code_events_found']} names found in code")
        print(f"  matched:                {s['matched']}")
        if missing_in_code:
            print("  MISSING IN CODE (spec says implemented):")
            for n in missing_in_code:
                print(f"    - {n}  [{spec_events[n]['category']}/{spec_events[n]['status']}]")
        if undocumented:
            print("  UNDOCUMENTED IN CODE (fired but not in spec):")
            for n in undocumented:
                locs = ", ".join(code_events[n][:2])
                print(f"    - {n}  @ {locs}")
        if planned:
            print(f"  planned (not expected in code): {', '.join(sorted(planned))}")
        if not missing_in_code and not undocumented:
            print("  OK - spec and code are in sync")

    drift = bool(missing_in_code or undocumented)
    return 1 if drift and not args.warn_only else 0


if __name__ == "__main__":
    sys.exit(main())
