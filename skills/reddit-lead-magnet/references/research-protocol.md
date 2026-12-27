# Research protocol

## Collection scope

Use public Reddit posts and comments relevant to the brand, product, competitors, and buying category. Default to the most recent 12 months; expand to 24-36 months when direct discussion is sparse. Record the exact window used.

Use an authorized existing collection method. The workflow was developed with the `harshmaur/reddit-scraper` Actor on Apify; read `apify-collection.md` when reproducing that setup. Users must supply their own Apify account and authorization. A stated spend cap is a hard ceiling. Track collection cost internally, but never show collection tools or internal cost in the client-facing report.

For a useful front-end report, target 100-250 relevant records across at least 10 threads and several communities. A smaller sample can support a focused analysis, but the fixed seven-page report still requires the quote evidence below. Describe focused samples accurately and avoid precise population claims.

## Query groups

Collect across these groups:

1. Brand name, spelling variants, abbreviations, and product names.
2. Brand plus buyer-intent terms appropriate to the model. Ecommerce examples include review, worth it, return, shipping, size, fit, taste, subscription, and price. SaaS or app examples include demo, signup, onboarding, integration, migration, credits, limits, billing, support, cancel, alternative, and price. Service examples include quote, booking, process, timeline, trust, results, support, and price.
3. Named competitors and category alternatives.
4. Category problems and desired outcomes expressed without the brand name.

## Dataset schema

Store one post or comment per row with these columns:

- `recordType`
- `brand`
- `username`
- `community`
- `postTitle`
- `text`
- `upvotes`
- `createdAt`
- `url`
- `sourceWindow`
- `promotionalRisk`
- `medicalOrSafetyClaim`
- `sentimentDirection`
- `themes`
- `competitorsMentioned`
- `quoteCandidate`

Use semicolon-separated values for multi-label fields. Use `post` or `comment` for recordType, integer captured scores for upvotes, an ISO date/time for createdAt, a public Reddit post/comment URL for url, and a nonblank description for sourceWindow. Keep booleans explicit (`true` or `false`; the validator also accepts yes/no and 1/0). A review result blocks analysis counts until invalid values and duplicate text/source URLs are resolved; retain excluded originals separately for provenance. The validator checks data shape, not source authenticity or relevance.

## Cleaning

- Remove exact and near-duplicate records from counts.
- Exclude obvious promotion, shilling, affiliate language, and brand-controlled accounts from topic counts.
- Exclude irrelevant uses of the same brand word.
- Preserve original text and metadata even when a record is excluded.
- Treat themes as overlapping. One record may support more than one topic.

## Analysis

Calculate record counts and shares for the leading topics. Use counts as directional buyer-language evidence, not market prevalence.

Separate findings into:

- desired outcomes;
- proof buyers want;
- conversion blockers;
- product, service, or platform-use friction;
- post-purchase, onboarding, adoption, or fulfillment friction;
- competitor or alternative comparisons;
- exact phrases that could inform acquisition creative, landing pages, sales pages, demo pages, or booking flows.

Compare these findings with the current site. Credit existing strengths before recommending a change. Name one primary opportunity, not a list of equal priorities.

## Quote selection

- Quote verbatim. Use a contiguous excerpt when the full comment is too long.
- Never merge comments or correct the user's wording beyond normalizing repeated whitespace.
- The fixed report requires nine displayed quote metadata lines. Each displayed quote must have at least five captured upvotes, and at least two must have ten or more.
- Confirm this evidence is available before report production. If it is not, stop and report insufficient evidence. Do not fabricate evidence or bypass the validator. A different report format requires separate explicit approval; it is outside this locked-template workflow.
- Never use a lower-upvote comment on the preview or primary-opportunity page.
- Avoid comments that rely on unverified health claims as proof.
- Display `u/username · r/community · N upvotes · Mon YYYY`.
- Do not display hyperlinks in the report.
- Keep the source URL in the dataset and slide speaker notes.

## Competitor analysis

Pull competitor evidence when it changes the recommendation. Look for:

- why buyers choose the competitor;
- where buyers distrust or abandon it;
- which proof or benefit the competitor already owns;
- language buyers use to compare the products;
- a benefit the target brand emphasizes that buyers treat as secondary;
- an opportunity the target brand is under-prioritizing.

Do not add competitor findings merely to fill a page.
