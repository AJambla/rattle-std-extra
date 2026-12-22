#!/usr/bin/env python3
"""Minimal CI hygiene checks for rattle-std-extra modules."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
VALID_DOMAINS = {"math", "bits", "slice", "algo", "collections", "bytes"}
SPDX_MARKER = "SPDX-License-Identifier: Apache-2.0"

# Patterns that violate Agent.md / MODULE-SPEC.md contract integrity rules.
FORBIDDEN_RT_PATTERNS = [
    (re.compile(r"\brequires\s*\{\s*false\s*\}", re.IGNORECASE), "vacuous `requires { false }`"),
    (re.compile(r"\bsorry\b"), "unproven escape `sorry`"),
    (re.compile(r"\badmit\b"), "unproven escape `admit`"),
    (re.compile(r"\baxiom\b"), "unproven escape `axiom`"),
    (re.compile(r"\bunimplemented!\s*\("), "stub `unimplemented!`"),
    (re.compile(r"\btodo!\s*\("), "stub `todo!`"),
    (re.compile(r"\bTODO\b"), "unfinished `TODO` marker"),
]


def main() -> int:
    errors: list[str] = []

    module_bazel = ROOT / "MODULE.bazel"
    if not module_bazel.is_file():
        errors.append("Missing root MODULE.bazel")
    elif "REPLACE_WITH_RATTLE_COMMIT_SHA" in module_bazel.read_text(encoding="utf-8"):
        errors.append("MODULE.bazel still contains REPLACE_WITH_RATTLE_COMMIT_SHA")

    readme_text = (ROOT / "README.md").read_text(encoding="utf-8") if (ROOT / "README.md").is_file() else ""
    modules_dir = ROOT / "modules"
    module_count = 0

    if modules_dir.is_dir():
        for domain_dir in sorted(p for p in modules_dir.iterdir() if p.is_dir()):
            if domain_dir.name not in VALID_DOMAINS:
                errors.append(f"Invalid domain '{domain_dir.name}' (allowed: {sorted(VALID_DOMAINS)})")
                continue

            for mod_dir in sorted(p for p in domain_dir.iterdir() if p.is_dir()):
                module_count += 1
                rel = mod_dir.relative_to(ROOT).as_posix()

                for req in ("BUILD.bazel", "README.md", "src/lib.rt"):
                    if not (mod_dir / req).is_file():
                        errors.append(f"{rel}: missing required file '{req}'")

                build_file = mod_dir / "BUILD.bazel"
                if build_file.is_file():
                    text = build_file.read_text(encoding="utf-8")
                    if SPDX_MARKER not in text:
                        errors.append(f"{rel}/BUILD.bazel: missing '{SPDX_MARKER}'")
                    if re.search(r"\bproved\s*=\s*False\b", text):
                        errors.append(f"{rel}/BUILD.bazel: forbidden 'proved = False'")

                rt_file = mod_dir / "src/lib.rt"
                if rt_file.is_file():
                    text = rt_file.read_text(encoding="utf-8")
                    if SPDX_MARKER not in text:
                        errors.append(f"{rel}/src/lib.rt: missing '{SPDX_MARKER}'")
                    for pattern, label in FORBIDDEN_RT_PATTERNS:
                        if pattern.search(text):
                            errors.append(f"{rel}/src/lib.rt: forbidden {label}")

                if rel not in readme_text:
                    errors.append(f"{rel}: not linked in root README.md module table")

    if errors:
        print(f"FAIL: {len(errors)} hygiene issue(s) found:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"OK: {module_count} module(s) passed hygiene, SPDX, index, and anti-cheat checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
