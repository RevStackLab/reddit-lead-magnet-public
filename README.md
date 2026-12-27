# Reddit Voice-of-Customer Lead Magnet

A Codex skill that turns public Reddit discussion into a branded buyer-research report.

Give it a business website and authorized Reddit data. It compares what buyers value, question, and struggle with against the business's current messaging, then produces a one-page preview, seven-page report, editable PowerPoint, and supporting research files.

I built it to create something useful for a prospective client before a sales conversation. This package shares the instructions, fixed report template, and Python quality checks behind that process.

## See the format

![Blank report template preview](examples/template-preview.png)

This is the neutral blank template, not customer research or a case study. The seven-page PowerPoint master is included in the skill. An independent real-website test was completed using a historical authorized Reddit export; its research files are deliberately excluded from this public package. See [TESTING.md](TESTING.md) for what was tested and what was not.

## What you need

- Codex with local file access, Python 3.9+, authorized website/data access, and tools that can edit and render PowerPoint and export PDF.
- Your own Reddit export, or your own authorized collection account with a budget you approve before collection.
- A business website URL and optional competitor URLs.

This is an assisted research workflow, not a hosted app or one-command generator. The included Python scripts validate files; they do not collect data or render reports. The skill is free under MIT; AI services and paid collection have separate costs.

## Install

Download this repository using **Code → Download ZIP** and extract it. Copy the complete `skills/reddit-lead-magnet` directory into:

```text
$HOME/.agents/skills/reddit-lead-magnet
```

Keep `SKILL.md`, `assets`, `references`, `scripts`, and `agents` together. If you already have a skill with this name, preserve that copy before replacing it.

Alternatively, ask Codex's skill installer:

```text
Install the skill from https://github.com/RevStackLab/reddit-lead-magnet-public/tree/main/skills/reddit-lead-magnet
```

If the skill does not appear, restart Codex. [Official skill setup guidance](https://learn.chatgpt.com/docs/build-skills).

## Try it

### With an existing export

```text
Use $reddit-lead-magnet for https://example.com with my authorized Reddit export at [file path]. Spend $0 on new collection. First check the required columns, relevance, available quotes, and PowerPoint/PDF tools. Show me the scope and proposed CTA, then create the preview, full PDF, editable PPTX, and research bundle. Stop if the evidence is insufficient; do not invent quotes or scores.
```

Replace the example URL and file path with your inputs.

### With your own collection account

```text
Use $reddit-lead-magnet for https://example.com. First inspect the business, check the report tools, and propose a bounded Reddit collection plan using my authorized account. Show expected results, costs, deduplication, and a small pilot. Ask me to approve a hard spend cap before any paid request. Then review the evidence and proposed CTA before producing the report.
```

## How it works

1. Review the business website, conversion point, branding, and current messages.
2. Collect or load relevant public Reddit posts/comments through an authorized method. The original workflow used [harshmaur/reddit-scraper on Apify](https://apify.com/harshmaur/reddit-scraper); bring your own account and verify current pricing.
3. Clean and review the evidence, including duplicates, promotional risk, dates, and exact quotes.
4. Compare buyer language with the website and choose one practical opportunity to test.
5. Fill the included seven-page template, validate it, render every page, and export the report bundle.

## Evidence and output limits

The fixed template requires nine displayed quote metadata lines, all with at least five captured upvotes; at least two must have ten or more. If the data cannot support that format, stop and report insufficient evidence. Upvotes are captured observations, not proof of authenticity or representativeness. Never fabricate or inflate evidence.

Older discussion must be labeled historical. User-reported outcomes are customer language, not verified medical, financial, legal, or performance claims. Review commercial CTAs and any guarantee before using them.

Read [QUICKSTART.md](QUICKSTART.md) for validation commands and troubleshooting. Read [TESTING.md](TESTING.md) for the tested environment and limits.

## Share or contribute

Share this repository link so people get the setup instructions as well as the download. A ready-to-edit community introduction is in [COMMUNITY_NOTE.md](COMMUNITY_NOTE.md). Do not publish your credentials or completed client/prospect research in issues or contributions.

[Release notes](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)
