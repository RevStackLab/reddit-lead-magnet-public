# Reddit Lead Magnet

A reusable Codex skill for creating Reddit-based buyer-research reports and lead magnets.

I originally built this for outbound campaigns targeting paid ads agencies serving e-commerce brands, then expanded it into SaaS and other verticals. The idea was to show the agency something useful it could use to start conversations with its own ideal clients.

## What it does

Give it a business website and authorized Reddit data. It compares the brand's marketing with what people are saying on Reddit, identifies buyer questions and messaging gaps, and creates:

- A one-page preview PDF
- A seven-page report PDF and editable PowerPoint
- Supporting research and source notes

You can attach your own intro offer to the report, such as creating ad concepts around the questions holding buyers up. Review and approve the offer before using it.

## Install

Ask Codex:

```text
Install the skill from https://github.com/RevStackLab/reddit-lead-magnet-public/tree/main/skills/reddit-lead-magnet
```

Or download **Code → Download ZIP** and copy the complete `skills/reddit-lead-magnet` folder into `$HOME/.agents/skills/`.

## Use it

```text
Use $reddit-lead-magnet for https://example.com. Check the business and available presentation/PDF tools, then plan the research and report. Use my authorized Reddit export or collection account. Ask before spending money, and show me the proposed offer before putting it in the PDF.
```

Replace the example URL with the business you want to research.

## What you need

- Codex with local file access, Python 3.9+, and PowerPoint/PDF tools
- Your own authorized Reddit export or collection account
- A business website URL

The original collection workflow used [this Apify Actor](https://apify.com/harshmaur/reddit-scraper). The skill is free; AI services and paid collection have separate costs. A collection account and report-rendering tools are not included.

## What's in the skill

Everything needed for the workflow lives in [skills/reddit-lead-magnet](skills/reddit-lead-magnet):

- `SKILL.md` contains the workflow instructions.
- `references/` contains the research, report and setup guides.
- `scripts/` contains the data/report checks and chart-data helper.
- `assets/` contains the report template and preview.
- `agents/` contains the Codex display settings.

[Detailed setup and troubleshooting](skills/reddit-lead-magnet/references/setup.md)

## Report preview

![Blank report template](skills/reddit-lead-magnet/assets/template-preview.png)

This is the blank template. A real-website test using a historical Reddit export produced the report and PDF; private research is not included here.

The fixed format needs nine usable quote excerpts with at least five captured upvotes each, including two with ten or more. If the data is too thin, report that rather than inventing evidence. Label historical discussion and review original sources before using the findings.

## License

[MIT](LICENSE). You can use and adapt the skill, including for commercial work, while preserving the license notice.
