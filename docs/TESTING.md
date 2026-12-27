# Testing and compatibility

Reviewed December 27, 2026. Release v1.0.1-beta; template version locked-report-master-v1.0.1.

## Package and validator checks

The offline suite contains 20 tests covering valid/malformed CSV data, source duplicates, promotional exclusions, actual presentation slide order, missing relationships, locked geometry, repaired PNG integrity, and chart cache/workbook synchronization. Sync cases include unsupported/external references, formula preservation, exact numeric values and refusing overwrite.

The skill structure and all relative reference files were checked. A clean extracted download was checked with Python 3.9.6. The Python validators, sync helper and test suite use only the standard library. The report master contains neutral placeholder SVGs and valid matching PNG fallbacks, with no embedded prior-brand photography or external relationships found in the reviewed package.

## Real website and historical export test

A public ecommerce website was reviewed on December 27, 2026 and compared with an existing authorized historical Reddit export. The test preserved 227 original records, retained 68 reviewed operational-language records, and selected nine exact nonmedical comment excerpts. The workflow produced an editable seven-page report, one-page preview, full PDF, research CSV, source note and QC record. All seven exported PDF pages were visually inspected. Native chart values were checked against their embedded worksheet and the reviewed counts.

This exercised existing-export-to-report production. It did not perform a new paid collection, refresh original Reddit pages, measure business results, or establish universal source authenticity. Historical discussion was labeled, medical outcomes were not used as proof, and current website strengths were acknowledged. The real-company report and research files remain private and are not included in this repository.

## Tested environment

- Codex in the desktop app on macOS, using the host's bundled artifact capabilities, bundle 26.1221.11919.
- PowerPoint import/edit/render: host-provided Artifact Tool 2.8.268; editable chart/source checks and package re-import.
- PDF export: LibreOfficeDev 26.8.0.0.alpha0 from the host runtime; page inspection with Poppler.
- Python: offline release tests on 3.9.6; auxiliary private PDF/workbook checks on 3.12.16.

These are test observations, not dependencies to download from this repository. The artifact runtime is provided by the host environment and is not bundled or installed by this skill. Your tools must support equivalent PowerPoint editing, rendering and PDF export. Other Codex surfaces, operating systems, presentation engines and standalone chat environments were not independently tested. Native Microsoft PowerPoint was not used for this test.

## Before relying on a report

Review the source records and exclusion reasons; verify exact quotations and observation dates; approve the CTA; check chart values against the reviewed denominator; sync backing workbook cells; run the full validator; inspect every slide and PDF page. Automated checks complement source and visual review.

Apify's linked Actor documentation was reachable during this review. No live Actor run or paid collection path was tested in this release session. Verify current schema, pricing, account authorization and hard limits before any paid run.
