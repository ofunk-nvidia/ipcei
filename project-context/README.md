# Project-owned context

Transferred from PC-Setup on 1 December 2026 at the user's explicit request.

This directory is the maintained project source for its rules, imported guidance,
knowledge and draft history. Shared computer rules still come from PC-Setup.
This ownership and local-file lookup replaces obsolete Oracle/MCP storage and
central-project-copy instructions in imported documents. All subject-matter,
security, authorization, publishing and review requirements remain in effect.
Existing newer project files remain authoritative for their current implementation.

Load the common rules through the local PC-Setup reader using the actual project
path. Where that reader delegates to Design8, retain Design8 as the direct standard.
Read imported agent guidance and the rules marked `core` below. Apply a `resolved`
rule only for its selected skill/task from `project.json`; blocked, retired or
unresolved rules are not activated by this transfer. Resolve paths mentioned inside
imported document bodies against their original project location, not the hashed
`documents/` directory. The index below links the preserved copies.

## Project rules

| Rule | Status | Skill | Source |
| --- | --- | --- | --- |
| project-rule-1 | core |  | [project-rule-1.md](rules/project-rule-1.md) |
| project-rule-2 | core |  | [project-rule-2.md](rules/project-rule-2.md) |
| project-rule-3 | core |  | [project-rule-3.md](rules/project-rule-3.md) |

## Imported documents

| Original project name | Kind | Preserved source |
| --- | --- | --- |
| `D:\srv\github\ofunk-nvidia\ipcei\AGENTS.md` | agent-instructions | [5e4b4f7233f0-AGENTS.md](documents/5e4b4f7233f0-AGENTS.md) |
| `D:\srv\github\ofunk-nvidia\ipcei\instructions.ttl` | startup-anchor (historical) | [54391a3dbfd7-instructions.ttl](documents/54391a3dbfd7-instructions.ttl) |
| `D:\srv\github\ofunk-nvidia\ipcei\PLAN.md` | knowledge | [4bb96c5c25e6-PLAN.md](documents/4bb96c5c25e6-PLAN.md) |
| `D:\srv\github\ofunk-nvidia\ipcei\rdf\knowledge.ttl` | project-rdf (historical) | [621305732e27-knowledge.ttl](documents/621305732e27-knowledge.ttl) |
| `D:\srv\github\ofunk-nvidia\ipcei\rdf\README.md` | knowledge | [1f28382ee660-README.md](documents/1f28382ee660-README.md) |
| `D:\srv\github\ofunk-nvidia\ipcei\rdf\shapes.ttl` | project-shapes (historical) | [f395d985f305-shapes.ttl](documents/f395d985f305-shapes.ttl) |
| `D:\srv\github\ofunk-nvidia\ipcei\README.md` | knowledge | [178e659af915-README.md](documents/178e659af915-README.md) |
| `D:\srv\github\ofunk-nvidia\ipcei\skizze\00-Gliederung.md` | knowledge | [60341f98f2d7-00-Gliederung.md](documents/60341f98f2d7-00-Gliederung.md) |

## Draft revisions

0 revision(s) are indexed in [drafts/index.json](drafts/index.json).
Drafts remain drafts and are not active instructions or published releases.

The [project catalog](project.json) retains identifiers and selection metadata.
The [handoff receipt](handoff.json) records original paths and SHA-256 values.

## Link provenance

Relative links in imported copies have been rebased for their new location.
References whose historical source is absent from the published snapshot remain
plain text, rather than misleading links. `handoff.json` retains each original
SHA-256 alongside the current digest and the exact link changes.

## Public export boundary

Imported documents with internal repository links or real account/deployment details
remain complete in the ignored `local-only/` directory. Their public paths contain
explicit ownership/provenance placeholders. These placeholders are not deployment
evidence. The handoff receipt records the original and public-file digests.
