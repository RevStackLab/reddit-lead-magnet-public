# Quick start

## Check the environment first

The tested path is Codex in the desktop app on macOS with authorized web access, Python 3.9+, PowerPoint editing/rendering, and PDF export. The bundled validators need only Python's standard library. Report creation also needs presentation/PDF tools supplied by your environment; those tools are not included in this repository. The existing-export path was tested in Codex on macOS. Other environments need their own presentation/PDF tool check.

If Codex cannot edit/render PowerPoint or export PDF, stop at the research plan and configure those capabilities before promising the report outputs. A plain chat-only environment is insufficient.

## Install and supply inputs

Follow the repository README to copy the full skill folder or use the skill installer. Supply a business URL, existing authorized export or collection authorization, research window, output folder, and optional competitor URLs/approved offer. Use the starter prompt in the repository README.

Before paid collection, review the charging unit, expected result count, estimated cost, deduplication, pilot size and hard cap. Approve the cap explicitly. No token or paid account is included.

## Check evidence before writing

The CSV schema is in skills/reddit-lead-magnet/references/research-protocol.md. The fixed report needs nine traceable comment excerpts at five or more upvotes, including two at ten or more. Review relevance and source authenticity yourself; a validator cannot establish those. If the evidence is sparse, stop rather than filling the template with invented material.

Preserve excluded rows with reasons outside public source control. Topic shares use reviewed included rows as the denominator; overlapping topics need not total 100%. Reactions to the same account are not separate incidents. Keep dates and the actual source window visible.

## Validate from the repository root

```sh
python3 skills/reddit-lead-magnet/scripts/validate_report.py skills/reddit-lead-magnet/assets/locked-report-master-v1.pptx --structure-only
python3 skills/reddit-lead-magnet/scripts/validate_dataset.py /absolute/path/to/included-research.csv
python3 skills/reddit-lead-magnet/scripts/sync_chart_workbook.py /absolute/path/to/draft.pptx /absolute/path/to/report.pptx
python3 skills/reddit-lead-magnet/scripts/validate_report.py /absolute/path/to/report.pptx
```

For reports with an embedded chart workbook, the sync step aligns its existing cells with the chart caches; verify those chart values against your reviewed research first. It preserves the slide layout and writes a new output. A literal-only blank chart has no workbook to synchronize.

Use --structure-only only for the blank master. A finished report must pass the full check. Then render and inspect every slide and PDF page; a machine pass does not prove source authenticity, recommendations, legibility or PDF fidelity.

## Expected outputs

One-page preview PDF, seven-page report PDF, editable PPTX, research CSV, optional workbook, source/sample note, QC log, and a ZIP with START_HERE. The supplied asset and contract use template version locked-report-master-v1.0.1. The stable filename remains locked-report-master-v1.pptx.

The commercial CTA needs your approval. A suggested offer is not a guarantee you have already agreed to deliver. Keep the approved offer separate from the research conclusion.

## Troubleshooting

- Skill unavailable: check SKILL.md sits directly inside the installed reddit-lead-magnet folder; preserve all supporting subfolders. Restart Codex if needed.
- Dataset rejected: repair normalization or evidence gaps; do not invent missing values. Repeated source URLs with tracking variants are duplicates.
- Blank master fails full validation: expected; blank quote scores are placeholders. Run --structure-only for that file.
- Report rejected: restore the locked layout or correct supported content. Do not bypass checks.
- Not enough qualifying quotes: report insufficient evidence; agree a different scope or format separately.
- No PDF/presentation tooling: configure the capability before production; do not treat the validators as a renderer.
