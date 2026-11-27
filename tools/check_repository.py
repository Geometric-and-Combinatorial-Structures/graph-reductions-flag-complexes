#!/usr/bin/env python3
"""Check local documentation links and the inputs to the recorded closure calculation."""
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "tools"))
from integrity import payload


def main():
    links = 0
    for name, path in payload(ROOT):
        if path.suffix != ".md":
            continue
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            location = target.partition("#")[0]
            if location and not re.match(r"^[a-z]+:", location):
                if not (path.parent / unquote(location)).exists():
                    raise ValueError(f"Broken link in {name}: {target}")
                links += 1
    closure = json.loads((ROOT / "verification/closures51/run.json").read_text())
    if not (closure["PASS"] and closure["classifier_exit"] == 0 and
            closure["exact_class_sets_equal"] and
            closure["non_strong_isomorphism_classes"] == closure["reference_classes"] == 2271):
        raise ValueError("Incomplete reference calculation for the 51 initial graphs")
    for name, digest in closure["inputs"].items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Reference calculation input differs: {name}")
    print(json.dumps({"local_documentation_links": links, "closure_inputs_verified": True}))


if __name__ == "__main__":
    main()
