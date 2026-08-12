# Report specification

## Deliverables

Create:

1. One-page preview PDF.
2. Seven-page full PDF.
3. Editable PPTX.
4. Research CSV and, when useful, an XLSX workbook.
5. Plain-text source and sample-size note.
6. Plain-text QC log.
7. ZIP bundle with a `START_HERE` file.

Preserve prior versions. Use a new version suffix for revisions.

## Seven-page narrative

Use `assets/locked-report-master-v1.pptx` as the only layout source. Preserve the exact seven page types, element positions, sizes, typography, quote treatment, card structure, table structure, spacing, page numbers, footers, and CTA placement. Change only the logo, brand colors, product imagery, visible copy, chart data, quote metadata, and speaker-note sources.

### 1. Executive preview

- State the main positive finding and the clearest opportunity.
- Show the business, offer, source base, date window, record count, thread count, and community count.
- Use this visible source-line pattern: `[BRAND] WEBSITE + [N] PUBLIC REDDIT POSTS AND COMMENTS · [WINDOW] · [THREADS] THREADS · [COMMUNITIES] COMMUNITIES`.
- Include one concise recommendation.
- Make this page useful as the standalone preview.

### 2. What buyers discuss

- Rank the leading topics in a simple chart.
- Show one clear action near the title.
- Include one or two strong, specific Reddit comments.

### 3. Biggest opportunity

- Name the primary commercial opportunity.
- Support it with a count and exact comments.
- Give three or four concrete answers, assets, or changes the brand should add.

### 4. Double down on what works

- Credit an existing marketing strength.
- Show evidence that supports or qualifies it.
- Explain one practical way to make the strength more persuasive.

### 5. Ownership or post-purchase friction

- Show the operational issues that can weaken an otherwise good product experience.
- Use two or three specific comments.
- End with one action the business can take before the primary conversion event or immediately afterward.

### 6. What to keep and what to add

- Put current strengths on the left.
- Put unanswered buyer questions near the primary conversion point on the right.
- End with the single biggest opportunity.

### 7. Path forward and CTA

- Present three tests in priority order.
- For each test, show the change, proof or asset, and a business-model-appropriate measure.
- Add the approved front-end offer and a direct CTA.
- Define success against an agreed current control and metric.

## Design system

- Clone the locked master; never redraw or recreate its layout.
- Keep the 16:9 page size and exact element geometry.
- Preserve all element counts and z-order. Do not add, delete, move, resize, or regroup elements.
- Preserve font families, sizes, weights, alignment, quote treatment, headers, page numbers, footers, cards, chart frame, comparison columns, table, and CTA placement.
- Replace only logo content, image content, brand-color roles, visible copy, chart categories and values, and speaker-note sources. Adapt labels such as purchase, signup, demo, booking, or enrollment without changing their position or style.
- Keep brand colors as high-contrast accents within the existing color roles.
- Fit logos and images inside their existing frames without distortion.
- Do not use Gamma, a blank presentation, another deck, or a previous brand report as the layout source.
- Do not generate speculative finished ad creative as the report deliverable.

The machine-readable rules live in `references/template-contract-v1.json`. Do not edit the locked master or contract during normal report production.

## Copy limits

- Enforce the field limits in `references/template-contract-v1.json` before rendering.
- Headline: usually 6-12 words and always within its locked character limit.
- Subtitle: one sentence under 24 words and within its locked character limit.
- Action or recommendation: one or two short sentences.
- Limit charts to the few topics needed to make the decision.
- Use excerpts for long comments while preserving exact wording.
- Avoid more than three evidence cards on one page.

When copy does not fit, shorten the copy. Never shrink the font, enlarge the box, move another element, or change the layout.

## Visible source treatment

Show the brand website and Reddit source base together on page one. Use a short footer such as:

`PUBLIC REDDIT POSTS + COMMENTS · REVIEWED [DATE]`

Do not name collection vendors or show internal costs. Keep full URLs in data files or speaker notes.
