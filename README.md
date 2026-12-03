<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-facebook-ads-mcp&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - Facebook Ads MCP skills for Claude</h1>

<p align="center"><strong>Facebook Ads MCP skills from <a href="https://www.get-ryze.ai/">Ryze AI</a> let Claude check spend, review placements, diagnose pixel events and draft launch briefs.</strong> Connect <a href="https://www.get-ryze.ai/">Ryze AI</a> to let Claude pull your Facebook and Instagram ad data directly. These open-source skills work in Claude Code, Claude.ai and Claude Desktop.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#install">Install</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-facebook-ads-mcp&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

https://github.com/user-attachments/assets/0c6576e4-0b85-44b8-8100-50c77065543f

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - Facebook Ads MCP skills for Claude workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Review budget pacing and placements from supplied reports | ✅ | ✅ |
| Draft a launch brief and triage supplied pixel or CAPI evidence | ✅ | ✅ |
| Pull authorized Meta Ads spend and budgets into Claude | ❌ | ✅ |
| Pull current placement breakdowns from the connected account without an export | ❌ | ✅ |

These skills review Facebook Ads from reports you provide without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time pulling campaign data from a connected Meta Ads account.

## Install

For local installation, run `claude plugin marketplace add .` from the unpacked repository root, then use the same install command.

**Claude Code.** Enter these commands at the Claude Code prompt:

```text
/plugin marketplace add Ryze-AI-Adgent/ryze-ai-agent-facebook-ads-mcp
/plugin install facebook-ads@facebook-ads-mcp
```

**Claude.ai or Claude Desktop.** In **Customize > Skills**, choose **+ > Create skill > Upload a skill**. Upload one ZIP per skill. Each ZIP contains the skill folder at the top level, for example `facebook-ads-budget-pacing/SKILL.md`. You can also zip the skill folder yourself.

**First check.** Ask "Will my Facebook ads land on budget this month?" Share your budget target and an export with daily spend for the current month. Claude estimates month-end spend and identifies campaigns whose budgets you could adjust.

To update in Claude Code, run `/plugin marketplace update facebook-ads-mcp`. In your terminal, run `claude plugin update facebook-ads@facebook-ads-mcp`, then run `/reload-plugins` in Claude Code. On Claude.ai or Desktop, upload the new ZIPs. See the [changelog](.github/CHANGELOG.md).

## The four skills

| Skill | Ask Claude | What you get |
|---|---|---|
| [Budget pacing](skills/facebook-ads-budget-pacing/SKILL.md) | "Will I overspend this month?" | A month-end spend estimate and suggested budget changes |
| [Placement report](skills/facebook-ads-placement-report/SKILL.md) | "Should I turn off Audience Network?" | Weekly costs by placement and a test to run if one looks weak |
| [Pixel and CAPI health](skills/facebook-pixel-capi-health/SKILL.md) | "Is Meta counting purchases twice?" | Likely duplicate or missing events and a fix list for your developer |
| [Campaign launch brief](skills/facebook-ads-campaign-brief/SKILL.md) | "How many ad sets can I launch with €9,000 this month?" | Ad sets, audiences, creatives and rules for when to pause an ad or raise the ad set's budget |

For account audits, creative fatigue and audience overlap, see [Meta Ads skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-meta-ads-skills).

## What to export

| Skill | What to bring |
|---|---|
| [Budget pacing](skills/facebook-ads-budget-pacing/references/export-guide.md) | Campaign spend by day, month to date, and current budgets. Bring ad set budgets if they are set there. |
| [Placement report](skills/facebook-ads-placement-report/references/export-guide.md) | Four full weeks of ad set results by placement. |
| [Pixel and CAPI health](skills/facebook-pixel-capi-health/references/export-guide.md) | Events Manager counts and match quality, website orders by day and Ads Manager purchases by day. |
| [Campaign launch brief](skills/facebook-ads-campaign-brief/references/export-guide.md) | Offer, budget, audiences and creatives, plus 28 and 90 days of past campaign results. |

## On your own or with [Ryze AI](https://www.get-ryze.ai/)

| Task | On your own | With [Ryze AI](https://www.get-ryze.ai/) |
|---|---|---|
| Read spend, budgets, placements and results | Export from Ads Manager | Claude pulls the data from Meta Ads |
| Compare purchases with shop orders | Export the orders | Claude pulls orders from Shopify when connected |
| Check Events Manager | Provide screenshots or a table | Provide the same screenshots or table |
| Change a pacing budget or pause an ad after launch | Apply the recommendation in Ads Manager | Confirm one change in chat before Claude applies it |
| Repeat a check | Export new data | Run the check on fresh data in a Claude scheduled task that supports the connector |

### Connect [Ryze AI](https://www.get-ryze.ai/)

- **Claude.ai or Claude Desktop.** Add a custom connector under **Settings > Connectors**. Use `https://connector.get-ryze.ai/mcp`.
- **Claude Code.** Install `ryze-connector@facebook-ads-mcp` with `/plugin install` after adding the marketplace.

Then connect Meta Ads inside [Ryze](https://www.get-ryze.ai/) and start a new Claude chat. For the pixel check, connect Shopify to pull orders. [Ryze setup guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-facebook-ads-mcp&utm_content=readme_connect_help) · [Connector details](connector/README.md)

## Trust

**No change on its own.** The pacing skill can change a budget and the launch brief can pause an ad after launch. Each change needs your confirmation in chat. The placement and pixel skills read data only. Keep tool approval on.

Claude processes the files you upload. The skills use [Ryze](https://www.get-ryze.ai/) when you connect it. [Ryze privacy policy](https://www.get-ryze.ai/privacy?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-facebook-ads-mcp&utm_content=readme_privacy)

## Limits

Provide Events Manager diagnostics and details of your offer. Create campaigns and edit placements in Meta. Fix the pixel setup in Meta or on your site. Each report labels projections and rules of thumb.

## FAQ

<a name="is-there-a-facebook-ads-mcp-server-for-claude"></a>

<details>
<summary>Is there a Facebook Ads MCP server for Claude?</summary>

Yes. [Ryze AI](https://www.get-ryze.ai/) runs the remote MCP server at `https://connector.get-ryze.ai/mcp`. MCP connects Claude to live Meta Ads data. The four skills tell Claude what to check and also work from exports. [Connect Ryze for free](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-facebook-ads-mcp&utm_content=readme_faq_connect)

</details>

<a name="does-this-cover-instagram-ads-and-audience-network"></a>

<details>
<summary>Does this cover Instagram ads and Audience Network?</summary>

Yes. The same Meta Ads account can include Facebook, Instagram, Messenger and Audience Network. The placement report reads the placements included in your data.

</details>

<a name="what-do-i-need-to-check-duplicate-purchases"></a>

<details>
<summary>What do I need to check duplicate purchases?</summary>

Bring daily browser, server and total Purchase counts from Events Manager. Compare them with online orders for the same dates. Ads Manager purchases help show how the issue affects reported ad results.

</details>

<a name="can-claude-launch-or-edit-ads-in-ads-manager"></a>

<details>
<summary>Can Claude launch or edit ads in Ads Manager?</summary>

You build and launch new ads in Ads Manager. After launch, the brief can pause an ad that meets the stop rule with your confirmation. The pacing skill can apply a budget change with the same approval.

</details>

<a name="what-if-a-report-gets-something-wrong"></a>

<details>
<summary>What if a report gets something wrong?</summary>

Share what you expected and the skill that produced the result. Remove account IDs and personal data. [Report a wrong result](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-facebook-ads-mcp/issues/new?template=wrong-result.yml)

</details>

## Sponsor [Ryze AI](https://www.get-ryze.ai/)

Use the skills with [Ryze](https://www.get-ryze.ai/), star this repo or share it with your team. [Connect Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-facebook-ads-mcp&utm_content=readme_sponsor_connect)

## Contributing

See the [contribution guide](.github/CONTRIBUTING.md) and [source credits](NOTICE).

**Integration guides**  
[Meta Ads](https://help.get-ryze.ai/integrations/meta-ads)

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - Meta Ads Claude Skills for Facebook and Instagram Ads](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-meta-ads-skills): Meta Ads Claude skills by [Ryze AI](https://www.get-ryze.ai/) for Facebook and Instagram audits, creative fatigue, overlap, and A/B tests.
- [Ryze AI - Meta Ad Library MCP and Claude Skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-meta-ad-library-mcp): Claude skills to compare captured Meta Ad Library creatives, angles and coverage.
- [Ryze AI - Conversion Tracking Claude Skills for Google Ads, Meta Ads, and GA4](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills): Claude skills to audit conversion counts, reconcile order IDs and gate checkout tracking changes from exports.

## License

[MIT](LICENSE)

Built and maintained by [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-facebook-ads-mcp&utm_content=readme_footer).

See [NOTICE](NOTICE) for attribution.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
