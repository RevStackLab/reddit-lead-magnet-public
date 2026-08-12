# Reddit Voice-of-Customer Lead Magnet

A reusable Codex skill for turning public Reddit conversations into a branded voice-of-customer lead magnet.

Give the skill a business website. It researches relevant Reddit posts and comments, compares buyer language with the business's current marketing, identifies the clearest commercial opportunity, and produces a one-page preview plus a seven-page report.

## What it produces

- One-page preview PDF
- Seven-page PDF
- Editable PowerPoint report
- Research CSV and optional workbook
- Source and sample-size note
- Quality-control log
- Download bundle

The included PowerPoint master and validation scripts keep the report structure and quality checks consistent between runs.

## Reddit collection setup

This workflow was developed and tested with the [`harshmaur/reddit-scraper`](https://apify.com/harshmaur/reddit-scraper) Actor on Apify.

We used our own Apify account and API token while developing it. **No API key, token, account credential, or completed client research is included in this repository.**

To reproduce the collection workflow:

1. Create or use your own Apify account.
2. Open the `harshmaur/reddit-scraper` Actor.
3. Run it from Apify's interface, an authorized Apify MCP connection, or the Apify API using your own account and token.
4. Use keyword search for discovery, then collect comments from the strongest relevant thread URLs.
5. Set and approve a spending cap before any paid run.

The Actor does not require a Reddit API key or Reddit login. Apify usage charges may apply. Check the Actor's current store page for pricing.

Never add an Apify token to this repository. If your setup requires a local token, keep it in a protected environment variable such as `APIFY_API_TOKEN`.

## Installation

The skill itself is in [`skills/reddit-lead-magnet`](skills/reddit-lead-magnet).

You can ask Codex's skill installer to install it from this GitHub repository, or copy the `skills/reddit-lead-magnet` folder into:

```text
$HOME/.agents/skills/reddit-lead-magnet
```

Restart Codex if the skill does not appear automatically.

## Example prompt

```text
Use $reddit-lead-magnet to research https://example.com. Compare its current messaging with public Reddit buyer language and create the branded preview, full report, and supporting research files. Use my authorized Apify setup, ask before spending money, and do not exceed my approved cap.
```

## Supported businesses

The workflow adapts to ecommerce, SaaS, apps, subscriptions, marketplaces, local services, B2B services, education, and coaching businesses.

## Responsible use

- Collect only public material using an authorized method.
- Follow Reddit's terms and applicable laws.
- Keep quoted language exact and traceable.
- Treat user-reported health, financial, legal, and performance outcomes as customer language, not verified claims.
- Do not commit credentials, private customer data, or completed prospect research.

## License

Released under the [MIT License](LICENSE). You may use, modify, redistribute, and commercially use the skill as long as the license notice is preserved.
