# Writing and quality control

## Voice

Write like an experienced strategist explaining a decision to a busy owner or marketing leader.

- Use clear, direct, natural language.
- Prefer concrete nouns and verbs.
- Use short sentences.
- State what the brand should do and why.
- Give credit before criticism.
- Make one point per page.
- Use product-specific nouns. If a sentence could appear unchanged in any brand deck, rewrite it.
- Read every headline, subtitle, and action aloud. Rewrite anything that sounds like strategy jargon rather than normal speech.

Avoid synthetic or abstract phrasing such as:

- `coded themes`
- `narrative architecture`
- `unlock the opportunity`
- `leverage customer sentiment`
- `buyer uncertainty vector`
- `decision-grade proof`
- `the next layer`
- `current presentation creates desire`
- `the angle is sound; the order can work harder`

Prefer:

- `what buyers discuss`
- `what the brand does well`
- `the biggest opportunity`
- `what to add near signup`, `before the demo`, or `near checkout`, depending on the business
- `how to test it`

Do not mention AI, prompts, scraping, actors, APIs, collection vendors, or internal cost in client-facing copy.

## Message QC

Confirm:

- Page one states the positive finding and primary opportunity.
- Every page contains an action, recommendation, or decision.
- The report does not repeat the same issue across multiple pages without adding a new decision.
- The current marketing comparison is accurate to the captured site.
- The same primary conversion event and outcome are used throughout the report.
- Ecommerce language does not appear in a non-ecommerce report unless it is literally accurate.
- Topic counts match the cleaned dataset.
- Every quote is exact and traceable to one dataset row.
- Every quote shows username, subreddit, upvotes, and date.
- The fixed report has nine quote metadata lines, every displayed quote has at least five captured upvotes, and at least two have ten or more. Insufficient evidence stops report production.
- The report does not convert user-reported health outcomes into product facts.
- The offer defines the deliverable, time window, agreed metric, and no-pay condition.
- No client-facing text names the collection method or internal cost.

## Visual QC

Render and inspect every slide individually at full size. Then export the PDF, render every PDF page, and inspect again.

Before rendering, compare the chart categories, series title, and numeric shares with the cleaned research counts and denominator. If the exported chart has cached references to an embedded XLSX workbook, run `python3 scripts/sync_chart_workbook.py <exported.pptx> <new-synced.pptx>` and use the new file. Verify every referenced workbook cell matches the chart cache exactly, including numeric precision. The script synchronizes already-verified caches; it does not establish that research counts are correct. Literal-only charts have no backing workbook to synchronize.

Then run:

`python scripts/validate_report.py <final.pptx>`

Require a passing result. This validator compares page count, page size, element count, element type, z-order, geometry, font sizes, page markers, copy limits, source treatment, quote metadata, upvotes, and prohibited client-facing language against `assets/locked-report-master-v1.pptx` and `references/template-contract-v1.json`.

Confirm:

- no clipping, overflow, overlap, misalignment, or text outside a card;
- consistent margins, typography, page numbers, footers, and brand treatment;
- charts and tables have readable labels;
- quotes and metadata remain readable;
- source count appears early;
- the CTA fits its container;
- no placeholder, broken glyph, or missing image remains.

Run the presentation overflow test after the template validator. Fix failures before delivery.

Use this release sequence:

1. Pass the dataset validator.
2. Verify chart counts against research, synchronize any embedded workbook from the verified chart caches, and pass the locked-template validator.
3. Pass the presentation overflow test.
4. Render and inspect all seven PPTX pages.
5. Export and render the PDF.
6. Inspect all seven PDF pages.
7. Confirm the preview is exactly page one of the approved full report.
8. Write the template version and all pass results into the QC log.

Do not deliver a report when any gate fails. Do not fix a fit problem by changing the master geometry or font sizes. Shorten the copy or replace the image while preserving its frame.

## Bundle QC

Verify that the ZIP opens and contains the preview PDF, full PDF, editable PPTX, research data, source note, QC log, and `START_HERE` file. Keep prior versions unchanged.
