---
name: reddit-lead-magnet
description: Research public Reddit discussion about a business, product, service, or competitors, compare buyer language with current marketing, and create a branded one-page preview plus a concise seven-page PDF/PPTX lead magnet with evidence, actions, an execution plan, and a CTA. Use for ecommerce, SaaS, apps, subscriptions, local services, B2B services, education, marketplaces, and other businesses when the user asks for Reddit voice-of-customer research, a messaging report, or a repeatable Reddit lead magnet.
---

# Reddit Lead Magnet

Build a credible, sales-useful report that gives the brand value before the call and creates a clear reason to discuss execution.

## Required inputs

Require a business URL. Accept optional competitor URLs, product or service focus, research window, spend cap, output location, and front-end offer. If a paid collection method is needed, obtain a spend cap before starting. Never store or display credentials.

## Collection setup

The workflow was developed and tested with the [`harshmaur/reddit-scraper`](https://apify.com/harshmaur/reddit-scraper) Actor using the operator's own Apify account and token. No token is bundled with this skill. Read `references/apify-collection.md` before collecting Reddit data. Require each user to supply or authorize their own Apify account, keep tokens outside the skill and outputs, and never print credential values. The Actor does not require a Reddit API key or Reddit login, although Apify usage charges may apply.

## Read before working

Read the following references completely:

- `references/research-protocol.md` before collecting or analyzing data.
- `references/apify-collection.md` before using Apify for collection.
- `references/business-model-adaptation.md` before defining queries, recommendations, metrics, or the offer.
- `references/report-spec.md` before writing or designing the report.
- `references/template-contract-v1.json` before editing the locked presentation.
- `references/writing-and-qc.md` before final copy and QA.

Use available presentation, PDF, and spreadsheet skills or equivalent authorized tooling for each artifact type. Before collecting data or promising outputs, confirm that the environment can edit the locked PPTX, export PDFs, render every page, and inspect spreadsheet-backed chart data. If a required tool is unavailable, report the missing capability and stop before paid collection. Follow the available tools’ rendering and validation requirements.

## Workflow

1. Inspect the business's current website, core product or service pages, comparison pages, claims, offer, primary conversion point, logo, colors, typography, and authentic imagery or interface screenshots.
2. Classify the business model using `references/business-model-adaptation.md`. Record the primary conversion event, desired outcome, adoption or ownership stage, KPI, and suitable front-end deliverable before research begins.
3. Collect relevant public Reddit posts and comments within the approved window and spend cap. Include brand terms, product or service names, common abbreviations, competitor terms, and category language.
4. Normalize the data to the schema in `references/research-protocol.md`. Run `scripts/validate_dataset.py` before analysis.
5. Remove duplicates, irrelevant records, and promotional-risk records from topic counts. Keep excluded records in the working data with a reason.
6. Code overlapping buyer topics, objections, desired outcomes, proof requests, comparison language, and post-conversion friction.
7. Compare Reddit evidence with the business's current marketing. Identify:
   - what the brand already communicates well;
   - how to strengthen that position;
   - the single clearest commercial opportunity;
   - what should change near the buying decision.
8. Select exact Reddit comments as evidence. The fixed report requires nine displayed quote metadata lines, each with at least five captured upvotes, including at least two with ten or more. Check evidence availability before producing the report. If the available evidence cannot meet these requirements, stop and report insufficient evidence; do not invent quotes, scores, or exceptions.
9. Write the seven-page narrative from `references/report-spec.md`. Give every page one clear action, recommendation, or decision.
10. Clone `assets/locked-report-master-v1.pptx`. Never start from a blank deck, a previous brand's deck, or a newly improvised design. Replace only the whitelisted content defined in `references/template-contract-v1.json`.
11. Apply authentic brand assets and colors without moving, resizing, adding, deleting, or restyling template elements. Adapt decision language to the business model without changing the layout. Do not create speculative finished ad creative unless the user explicitly requests it.
12. After presentation export, check the chart’s actual categories, series title, and numeric values against the cleaned research counts and denominator. When the chart uses cached references to an embedded XLSX, run `python3 scripts/sync_chart_workbook.py <exported.pptx> <new-synced.pptx>` to synchronize its existing backing cells from those already-verified caches. This standard-library script writes a new file, preserves cell styles and unrelated data/formulas, and stops on unsupported references or formula overwrites. Recheck that cache strings and embedded backing cells agree. A chart using only literal data has no backing workbook to synchronize. Then run `scripts/validate_report.py <final.pptx>`. Treat any failure as a hard stop. Fix the content or restore the locked template; never bypass the validator.
13. Export the one-page preview, full PDF, editable PPTX, research CSV/workbook, data-source note, QC log, and download bundle.
14. Render and inspect every slide and every PDF page. Revise until all QC gates pass.

## Report rules

- Lead with what the brand is doing well before naming the opportunity.
- Make the recommendation specific enough to test at the business's actual conversion point.
- Show the source base and sample size on page one.
- Use exact Reddit language as evidence; never invent, merge, or lightly rewrite quotes.
- Show username, subreddit, captured upvotes, and month/year under every quote. Do not show quote links in the visible report.
- Keep source URLs in working files or speaker notes.
- Never mention the collection provider, scraper, actor, API cost, internal workflow, or AI production in the client-facing report.
- Do not add defensive methodology or caveat pages. Include only limitations that materially change a decision.
- Treat health, financial, legal, performance, and other user-reported outcomes as customer language, not verified facts or advertising claims.
- Do not claim a creative will win unless the guarantee defines the control, metric, budget, audience, and attribution window.
- Record `locked-report-master-v1.0.1` in the QC log. The asset filename remains `locked-report-master-v1.pptx`; version 1.0.1 repairs its raster image fallbacks without changing the design.
- Reject any request or implementation that silently changes the seven page types, page order, element geometry, typography, quote treatment, table structure, or CTA placement. Obtain explicit user approval for a new master version instead.

## Front-end offer

Use the user's offer when provided. Otherwise draft this measurable structure for approval:

`In the next 7 days, we'll create and test [specific deliverable] against your current winner. If none wins on the agreed metric, you don't pay. Book the test.`

Keep the offer separate from the research conclusion. The report earns credibility; the CTA sells the next step.

## Stop conditions

Stop and ask before exceeding a spend cap, using an unapproved credential, making a materially different offer, changing the locked master or contract, publishing externally, or installing this experimental skill as an active personal skill.
