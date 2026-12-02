# Requirements, scope, and the WBS

[Project Management index](README.md) · Week 4, pp. 5–24 and Scope Management reading, pp. 2–29

**Product scope** describes the features the system will provide. **Project scope** describes the work needed to deliver those features. For the inventory audit prototype, product scope includes a zone count export. Project scope includes designing it, implementing it, testing it, and handing it over.

## From request to approval

| Process | What to produce |
| --- | --- |
| Plan scope management | Agree how to define, accept, and change scope |
| Collect requirements | Document stakeholder needs and link them in a requirements traceability matrix |
| Define scope | Write deliverables, boundaries, and acceptance criteria |
| Create the WBS | Decompose deliverables into work packages and describe them in a WBS dictionary |
| Validate scope | Ask the authorized stakeholder to review and formally accept completed deliverables |
| Control scope | Compare work against the scope baseline and process change requests |

The scope baseline includes the approved scope statement, WBS, and WBS dictionary. The reading explains guideline-based, analogy, top-down, bottom-up, and mind-mapping approaches to building a WBS.

## Inventory audit prototype

**In scope.** Capture counts by SKU and zone, consolidate by SKU, and export the audit list. **Outside scope.** Automatic adjustments to live inventory and additional warehouse rollout.

| Requirement | Requested by | Deliverable | Acceptance check |
| --- | --- | --- | --- |
| R1 · Record SKU and zone | Warehouse supervisor | Zone counting form | A scan in Zone A saves a line with the correct SKU and zone |
| R2 · Consolidate and export | Warehouse supervisor | Audit export | Counts of 4 and 6 for the same SKU in two zones yield a total of 10 and retain the zone detail |

Sample WBS for the pilot:

1. **Zone counting** → input form, barcode lookup, count record.
2. **Audit export** → consolidation, export file.
3. **Pilot handover** → acceptance test, sign-off.

Add a dictionary entry for each work package with an owner, expected output, and acceptance check. For example, the export owner is responsible for reconciling the totals against the input test counts. The [schedule note](04-schedule.md) turns those work packages into activities and dependencies.
