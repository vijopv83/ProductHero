# Selective domain and business composition

The six development modules remain the lifecycle. Industry packs describe domain context, BFSI overlays specialize financial workflows, and business modules supply horizontal requirements. None is a separately invoked skill, a complete application, backend, or an approved rule.

## Selection manifest

For new products/material scope choose one primary domain, optional justified secondary domains, relevant BFSI overlays and only needed horizontal modules. Read the [catalogue](../domains/README.md) or `domains/catalog.json` rather than every reference. BFSI overlays require DOM-01; include it once even when another domain is primary. Use DOM-05 when no specialist domain fits, not automatically for every product. For a routine approved edit, skip selection and reuse the existing requirements.

Run from the skill root:

```bash
python3 scripts/select_packs.py list
python3 scripts/select_packs.py select --primary DOM-04 --bfsi BFSI-03 --business BIZ-07 --business BIZ-16
```

Only selected packs and required parent dependencies are emitted with stable IDs, relative reference paths, design suggestions and deduplicated existing UI component IDs. The tool does not read every detailed pack, approve scope, write files or build an app. Record selected IDs and rationale in the actual project's canonical requirements (optional spec/pack-selection.json). If Python is unavailable follow the same selection rules manually.

## Resolve conflicts

1. Verify applicable mandatory controls, jurisdiction, governing documents, institution/product policy, effective date and rule owner. Preserve approved behavior; if it conflicts with a mandatory obligation, stop affected work and escalate. Do not guess.
2. Parent industry guidance provides shared context; an overlay specializes only applicable approved rules; horizontal modules supply workflow structure, not competing policy. Specific verified rules prevail over general suggestions within their scope.
3. Maintain one canonical glossary, rule/exception register, role matrix, state model and acceptance map. Deduplicate overlapping controls by requirement ID without deleting safeguards. Record incompatible rules and owner decisions; mark critical unknowns blocked.
4. Select design mode/direction per surface, preserve approved brand and UI stack. Component IDs are existing example markup, not new specialized widgets. Copy only needed patterns and wire approved handlers.
5. Carry applicable exception fixtures into actual verification; map requirement → rule → screen/action/state → test. Label synthetic data and mock integrations. Browser success does not prove production security, financial/clinical/AI accuracy or regulatory compliance.

## Examples

- NBFC audit: DOM-01 + BFSI-11 + BIZ-07 + BIZ-16 + BIZ-11; add BFSI-03 only for gold appraisal/custody.
- Fund administration: DOM-02 + DOM-03 + BIZ-03 + BIZ-09 + BIZ-16; separate PE closing/capital-call rules from HF dealing/NAV rules.
- Branch monitoring: DOM-04 + DOM-01 + BIZ-12 + BIZ-07.
- Learning: DOM-08 + BIZ-13 + BIZ-14; use BFSI-09 only for relevant financial compliance.
- FPO procurement: DOM-13 + BIZ-04 + BIZ-05 + BIZ-03.

Return approved working static HTML, relevant docs and actual test evidence. No extra reports solely because more packs exist. Changes to ProductHero itself use the Capability Preservation Gate.

## Interactive intake

If configuration is incomplete, ask only missing questions one at a time in the agent's terminal conversation. Show numbered choices when useful; accept plain language or stable IDs, and allow optional selections to be skipped. No graphical interface is required. Users can run `python3 scripts/configure.py` from the skill root for a standalone questionnaire; it prints a prompt to paste into the product workspace and never writes a project or launches an agent. Do not invoke the interactive script from a noninteractive agent process. For fully specified scope or routine edits, proceed without re-running intake.

Fund Administration: DOM-16 may be primary or additional. FA-01–FA-20 overlays include parent DOM-16 once, independent of PE/HF selection. Do not load all 20. Example: `python3 scripts/select_packs.py select --primary DOM-16 --domain DOM-02 --domain DOM-03 --fund FA-06 --fund FA-19 --business BIZ-03`. Confirm fund-specific accounting and integration source; do not assume vendor features.

The expanded catalogue includes Cybersecurity, Telecommunications, Energy & Utilities, LegalTech, Pharma & Life Sciences, Automotive, Media & Entertainment, IT Operations, Environmental & ESG, Nonprofit & NGO, Professional Services and Food & Beverage. Combine only applicable packs: e.g. Cybersecurity + IT Operations for incident/service dependencies, Pharma + Manufacturing for approved batch/quality scope, Food & Beverage + Hospitality for guest and kitchen scope. Preserve distinct industry rule ownership and use shared business modules rather than duplicating approvals.
