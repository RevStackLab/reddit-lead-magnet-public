# Apify collection setup

## Actor used to develop this workflow

Use [`harshmaur/reddit-scraper`](https://apify.com/harshmaur/reddit-scraper) when the user wants to reproduce the collection method used during development.

The development runs used the operator's own Apify account and token. This skill does not include or provide an Apify token. The Actor does not require Reddit API credentials or a Reddit login, but running it through Apify may incur usage charges.

## Credential rules

- Require the user to provide or authorize their own Apify account.
- Prefer an existing authorized Apify connection when available.
- When a local API token is required, read it from a protected environment variable such as `APIFY_API_TOKEN`.
- Never place a token in the skill directory, a command transcript, a report, a dataset, or a Git repository.
- Never print or return a token.
- Stop if the required authorization is unavailable.

## Two-pass collection pattern

1. **Discovery:** Search posts using the brand name, product names, spelling variants, competitors, category language, and buyer-intent terms. Start with posts only, a bounded time window, and conservative result limits.
2. **Thread enrichment:** Review the discovery results, select relevant high-signal thread URLs, and collect their comments with explicit per-thread and total limits.

Exclude NSFW material unless the user explicitly requests and authorizes it. Use a hard spending cap and confirm before expanding the window, result limits, or comment depth.

## Portability

Users may substitute another authorized Reddit collection method. Keep the normalized dataset schema and quality rules in `research-protocol.md` unchanged so downstream analysis and report validation remain consistent.
