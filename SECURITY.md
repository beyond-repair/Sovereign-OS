# Security Policy — Sovereign-OS

This repository currently ships **documentation, constitutional invariants, and a JSON schema only**. There is no running service, no secrets store, no production dependency surface, and no network listeners.

## Reporting

Open a private advisory or an issue on this repository. Do not file exploit how-tos against unimplemented subsystems as if they were live.

## Scope

- In scope: claim language, documentation accuracy, schema correctness, future CI secrets hygiene.
- Out of scope until implemented: OPA policy engines, event-store integrity, agent sandbox escapes, capital-kernel key material, tenant isolation enforcement. Those items in `docs/` and `CONSTITUTION.md` are **design intent**, not deployed controls.

## Known issues

None on the current docs-only + schema tree (Sweep-157 scan: no lockfile, no runtime, no open Dependabot alerts expected).
