# `AGENTS.md` — `rattle-std-extra`

This repository is a community-maintained library of small, formally verified **Rattle** (`.rt`) modules built with **Bazel** and proved with **AnTT**.

**Mandatory instructions for all AI coding agents:**
1. Read and follow [`Project-Docs/Agent.md`](Project-Docs/Agent.md).
2. When adding, proving, or reviewing a module, use the skill at [`skills/rattle-std-contrib/SKILL.md`](skills/rattle-std-contrib/SKILL.md).
3. Never weaken `ensures`, add vacuous `requires`, introduce unproven escapes, or claim verification passed without running `bazel build`.
