# Reddit Lead Magnet

A Codex skill that turns public Reddit conversations into a branded buyer-research report.

Give it a business website and authorized Reddit data. It compares what buyers are saying with the brand's current marketing, identifies useful questions and messaging gaps, and produces:

- A one-page preview PDF
- A seven-page report PDF and editable PowerPoint
- Supporting research and source notes

I originally built it to create something useful for a prospective client before a sales conversation, particularly for paid ads agencies working with e-commerce brands.

## Get started

Ask Codex:

```text
Install the skill from https://github.com/RevStackLab/reddit-lead-magnet-public/tree/main/skills/reddit-lead-magnet
```

Then give it a website:

```text
Use $reddit-lead-magnet for https://example.com. Check that you have the presentation/PDF tools needed, then plan the research and report. Use my authorized Reddit data or collection account. Ask me before spending money, and show me the proposed offer before putting it in the report.
```

Replace the example URL with the business you want to research. For manual installation, download **Code → Download ZIP** and copy the complete `skills/reddit-lead-magnet` folder into `$HOME/.agents/skills/`.

## What you need

Codex with local files, Python 3.9+, PowerPoint/PDF tools, and your own authorized Reddit export or collection account. The original collection workflow used [this Apify Actor](https://apify.com/harshmaur/reddit-scraper).

The skill is free. Your AI services and any paid data collection have their own costs. This is an assisted workflow; the skill does not include a hosted app, collection account or PDF renderer.

## Report format

![Blank report template preview](examples/template-preview.png)

This is the blank template, not a finished case study. A real-website test using a historical Reddit export produced the report and PDF; the research remains private.

## A few things to know

The fixed format needs nine usable quote excerpts with at least five captured upvotes each, including two with ten or more. If the research is too thin, stop and report that rather than inventing evidence. Keep historical discussion labeled, review the sources, and approve any commercial offer before using it.

[Detailed setup and troubleshooting](docs/QUICKSTART.md) · [What was tested](docs/TESTING.md) · [MIT License](LICENSE)
