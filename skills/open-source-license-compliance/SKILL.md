---
name: open-source-license-compliance
description: >
  Inventory open-source components, flag missing or conflicting licenses, track
  obligations (attribution, copyleft, patent), generate SBOM artifacts, and run
  release-readiness checklists. Use when auditing dependencies, preparing a
  release, responding to a license inquiry, or reviewing inbound contributions.
  Do not use for legal interpretation of license terms (escalate to counsel) or
  for security vulnerability scanning (see secure-code-and-config-review).
license: MIT
metadata:
  version: "0.5.0"
  tags: "compliance, licensing, open-source, sbom"
---

# Open-Source License Compliance

Maintain a defensible record of what open-source components are used, under what licenses, and that all obligations are met before shipping.

## Rules

1. **Inventory before shipping:** Every release must have a current component inventory with license identifiers (SPDX where available) and provenance (source repo, version, download URL).
2. **Flag missing or unclear licenses:** Components with no license file, non-standard terms, or dual-licensing options require explicit review before inclusion.
3. **Track obligations by license family:** Permissive (MIT, Apache-2.0, BSD), weak copyleft (LGPL, MPL), strong copyleft (GPL, AGPL), and proprietary/commercial each have different requirements for attribution, source disclosure, and linking.
4. **Generate SBOM artifacts:** Produce a machine-readable Software Bill of Materials (CycloneDX or SPDX format) for each release and archive it with the release notes.
5. **Automated tools are triage aids, not verdicts:** License scanners and AI outputs surface candidates for review; they do not replace human judgment or legal interpretation. When in doubt, escalate to counsel.
6. **Document exceptions:** Any decision to accept a non-standard license, to use a copyleft component in a proprietary product, or to deviate from default policy must be recorded with rationale, approver, and date.

## Component Inventory Template

```markdown
# Open-Source Component Inventory: <Product / Release>
**Date:** YYYY-MM-DD | **Owner:** <Role> | **Release:** <Version>

| Component | Version | License (SPDX) | Source URL | Obligation Type | Status |
|---|---|---|---|---|---|
| <library-a> | 1.2.3 | MIT | https://github.com/... | Attribution | OK |
| <library-b> | 4.5.6 | Apache-2.0 | https://github.com/... | Attribution + patent | OK |
| <library-c> | 2.0.0 | LGPL-2.1 | https://github.com/... | Weak copyleft | Needs review |
| <library-d> | 0.9.0 | UNLICENSED | https://github.com/... | Unknown | Blocked |

## Obligation Summary by License Family
| Family | Components | Key Obligations | Compliance Action |
|---|---|---|---|
| Permissive (MIT, BSD, Apache) | 42 | Attribution in NOTICE/docs | Include NOTICE file |
| Weak Copyleft (LGPL, MPL) | 3 | Source for modifications to these libs | Confirm dynamic linking or publish patches |
| Strong Copyleft (GPL, AGPL) | 0 | — | — |
| Unknown/Blocked | 1 | — | Resolve before release |
```

## Release Readiness Checklist

- [ ] Component inventory is current and complete (no UNLICENSED entries).
- [ ] SBOM (CycloneDX or SPDX JSON) generated and archived with release.
- [ ] Attribution file (NOTICE, THIRD-PARTY-LICENSES, or similar) includes all required credits.
- [ ] Weak/strong copyleft obligations satisfied (source disclosure, linking requirements).
- [ ] Any exceptions documented with rationale, approver, and date.
- [ ] No components flagged by automated scanners remain unreviewed.

## Escalation Triggers

Escalate to legal counsel when:
- A component has no license or uses non-standard terms requiring interpretation.
- A copyleft license (GPL, AGPL) may apply to proprietary code.
- Inbound contributions may introduce IP or patent issues.
- A customer or partner requests indemnification or license assurance.

## Checklist before finishing

- Is every component in the inventory traceable to a specific version and source?
- Are all UNLICENSED or unclear entries resolved or explicitly blocked?
- Is the SBOM artifact generated and stored with the release?
- Are exceptions documented, not just verbally approved?
