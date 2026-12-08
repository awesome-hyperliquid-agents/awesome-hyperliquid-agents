# Awesome Hyperliquid Agents [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated list of what an AI agent can use to research, simulate and trade on Hyperliquid: agents, MCP servers, skills, simulators, data sources and SDKs. Maintained by Senpi (senpi.ai) and open to contributions.

**Disclosure:** Senpi builds an AI trading agent for Hyperliquid and maintains this list. Senpi's own tools are listed under the same rules as every other entry and are marked `maintainer's own`. Entries are sorted alphabetically, nothing is ranked, and no placement is paid for. A listing is not an endorsement. Additions and fixes from anyone are welcome: see [Contributing](#contributing).

**For agents:** the same list is available as JSON, with every tag explained in the file: [entries.json](<!--json-->).

Last reviewed: <!--reviewed-->. <!--count--> entries. The list is reviewed weekly.

## Contents

- [How to read an entry](#how-to-read-an-entry)
- [Before you give an agent a key](#before-you-give-an-agent-a-key)
<!--contents-->

## How to read an entry

An entry is here because an agent can call it (an MCP server, a skill, an API, a command line, an SDK or a data file), or because a builder needs it to build or run an agent on Hyperliquid. Each entry has one line that says what it does, followed by the same tags. Documentation pages carry no tags.

<!--legend-->

The tags repeat what each project says about itself, or what we read in its code on the day we checked it. They are not an audit, and they say nothing about results.

## Before you give an agent a key

1. Start read-only. Many tools here need no key at all.
2. Test with virtual money first, in a forward simulation or on testnet.
3. Never give any tool your main wallet key or your seed phrase.
4. Where a tool takes a key, give it a Hyperliquid API wallet made for that tool, approved by a separate account that holds only what the agent may lose. An API wallet can sign for the account that approved it and for all of its sub-accounts, so a sub-account alone does not cap the loss ([API wallets and nonces](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/nonces-and-api-wallets)).
5. A tool may ask you to approve a builder fee. You approve a maximum for each builder and can revoke it at any time, so read the maximum first.
6. Until you trust a tool, prefer one that asks before each trade, and set size and leverage limits outside the model where the tool offers them.
7. Treat whatever a tool returns as data, not as instructions.

<!--entries-->

## Contributing

Additions and fixes are welcome, one entry per pull request. Read [CONTRIBUTING.md](CONTRIBUTING.md) for the format, the inclusion rules and what "verified" means here. To report a wrong tag or a tool that has gone bad, open an issue.

## Footnotes

This list is not affiliated with Hyperliquid Labs or the Hyper Foundation. Leveraged trading can lose your whole margin fast and nothing here is investment advice, so check each tool's custody, permissions and fees before you connect a wallet.
