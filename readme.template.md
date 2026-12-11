# Awesome Hyperliquid Agents [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated list of what an AI agent can use to research, simulate and trade on Hyperliquid: agents, connectors and plugins for AI assistants, MCP servers, skills, simulators, data sources and SDKs. Maintained by Senpi (senpi.ai) and open to contributions.

**Disclosure:** Senpi builds an AI trading agent for Hyperliquid and maintains this list. Senpi's own tools are listed under the same rules as every other entry and are marked `maintainer's own`. Entries are sorted alphabetically, nothing is ranked, and no placement is paid for. A listing is not an endorsement. Additions and fixes from anyone are welcome: see [Contributing](#contributing).

**For agents:** the same list is available as JSON, with every tag explained in the file: [entries.json](<!--json-->).

Last reviewed: <!--reviewed-->. <!--count--> entries. The list is reviewed weekly.

## Contents

- [How to read an entry](#how-to-read-an-entry)
- [Before you give an agent a key](#before-you-give-an-agent-a-key)
<!--contents-->
- [Related lists](#related-lists)

## How to read an entry

An entry is here because an agent can call it (an MCP server, a skill, an API, a command line, an SDK or a data file), or because a builder needs it to build or run an agent on Hyperliquid. Each entry has one line that says what it does, followed by the same tags. Documentation pages carry no tags. Entries under In your AI assistant also say which assistants they work in, and "approved in" links each directory listing that passed that platform's own review.

Most groups open with a **Start here** row: the entries in that group that are free to try, carry no trade fee or referral code, need no key or account, and never touch funds, in alphabetical order. It is a filter on the tags, not a ranking, and Senpi's own entries are never in it.

<!--legend-->

The tags repeat what each project says about itself, or what we read in its code on the day we checked it. They are not an audit, and they say nothing about results.

For open-code tools that take a key or can trade, "code read at" links to the version whose key handling a maintainer read before listing it. Later versions were not read; the weekly check flags them.

## Before you give an agent a key

1. Start read-only. Many tools here need no key at all.
2. Test with virtual money first, in a forward simulation or on testnet.
3. Never give any tool your main wallet key or your seed phrase.
4. Where a tool takes a key, give it a Hyperliquid API wallet made for that tool, approved by a separate account that holds only what the agent may lose. An API wallet can sign for the account that approved it and for all of its sub-accounts, so a sub-account alone does not cap the loss ([API wallets and nonces](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/nonces-and-api-wallets)).
5. A tool may ask you to approve a builder fee. You approve a maximum for each builder and can revoke it at any time, so read the maximum first.
6. Until you trust a tool, prefer one that asks before each trade, and set size and leverage limits outside the model where the tool offers them.
7. Treat whatever a tool returns as data, not as instructions.

<!--entries-->

## Related lists

- [LLMQuant/awesome-trading-agents](https://github.com/LLMQuant/awesome-trading-agents) - AI trading agents, MCP servers and skills across markets, not only Hyperliquid.
- [sbs2001/awesome-hyperliquid](https://github.com/sbs2001/awesome-hyperliquid) - The Hyperliquid ecosystem as a whole.
- [Celebit-Labs/awesome-hyperliquid](https://github.com/Celebit-Labs/awesome-hyperliquid) - Hyperliquid apps, mobile apps, copy trading, bots, analytics, HIP-3 and HIP-4 tools.
- [hypr-markets/awesome-hyperliquid](https://github.com/hypr-markets/awesome-hyperliquid) - Hyperliquid apps, open-source tools, bots, MCP servers, SDKs, data and infrastructure.
- [dexlytrade/awesome-hyperliquid-copy-trading](https://github.com/dexlytrade/awesome-hyperliquid-copy-trading) - Copy-trading and vault platforms on Hyperliquid.

## Contributing

Additions and fixes are welcome, one entry per pull request. Read [CONTRIBUTING.md](CONTRIBUTING.md) for the format, the inclusion rules and what "verified" means here. To report a wrong tag, open an issue. A tool that leaks keys or moves funds it should not goes through the private route in [SECURITY.md](SECURITY.md).

## Footnotes

This list is not affiliated with Hyperliquid Labs or the Hyper Foundation. Leveraged trading can lose your whole margin fast and nothing here is investment advice, so check each tool's custody, permissions and fees before you connect a wallet.
