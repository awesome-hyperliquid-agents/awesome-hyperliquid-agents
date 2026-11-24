# Awesome Hyperliquid [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated list of Hyperliquid tools, SDKs, trading bots, AI agents, MCP servers and data sources, maintained by Senpi (senpi.ai) and open to contributions.

**Disclosure:** Senpi builds an AI trading agent for Hyperliquid and maintains this list. Senpi's own tools are listed under the same rules as every other entry: each one is live, each line says what the tool does and what it needs (such as a sign-in), and entries are sorted alphabetically, so Senpi is not placed first by default. A listing is not an endorsement. Additions and fixes from anyone are welcome: see [Contributing](#contributing).

Last reviewed: 2026-11-23. The list is reviewed weekly.

## Contents

- [Official](#official)
- [SDKs and libraries](#sdks-and-libraries)
  - [Multi-language](#multi-language)
  - [TypeScript](#typescript)
  - [Rust](#rust)
  - [Go](#go)
  - [C# and .NET](#c-and-net)
  - [Java](#java)
  - [Solidity](#solidity)
  - [Command line](#command-line)
- [Trading bots and frameworks](#trading-bots-and-frameworks)
  - [Open source](#open-source)
  - [Hosted](#hosted)
- [AI agents and MCP servers](#ai-agents-and-mcp-servers)
- [Copy trading and trader research](#copy-trading-and-trader-research)
- [Analytics and data](#analytics-and-data)
  - [Explorers](#explorers)
  - [Dashboards](#dashboards)
  - [Data APIs](#data-apis)
- [Infrastructure](#infrastructure)
  - [Nodes](#nodes)
  - [RPC and data endpoints](#rpc-and-data-endpoints)
  - [Indexing](#indexing)
  - [Bridges](#bridges)
- [Learning](#learning)

## Official

- [Hyperliquid app](https://app.hyperliquid.xyz) - Official web app for trading Hyperliquid's perpetual and spot markets.
- [Hyperliquid docs](https://hyperliquid.gitbook.io/hyperliquid-docs) - Official documentation for HyperCore, HyperEVM, trading rules, HIPs and nodes, with a Markdown copy of every page and an [llms.txt](https://hyperliquid.gitbook.io/hyperliquid-docs/llms.txt) index for agents.
- [API reference](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api) - Info, exchange and WebSocket endpoints at `api.hyperliquid.xyz`, with signing, asset IDs and rate limits; testnet is `api.hyperliquid-testnet.xyz`.
- [Builder Tools](https://hyperliquid.gitbook.io/hyperliquid-docs/builder-tools) - The docs' own list of third-party HyperCore and HyperEVM tools: analytics, APIs, explorers, indexers, RPC, oracles, multisig and custody.
- [Ecosystem apps](https://hyperliquid.xyz/apps) - Official directory of apps by category: exchanges, mobile apps, lending, earn, NFTs, bridges and builder tools.
- [hyperliquid-dex](https://github.com/hyperliquid-dex) - Official GitHub organization with the Python SDK, node software and related tools.
- [hyperliquid-python-sdk](https://github.com/hyperliquid-dex/hyperliquid-python-sdk) - Official Python SDK for the info, exchange and WebSocket APIs, with examples for orders, API wallets, sub-accounts, vaults, multi-sig and HyperEVM (MIT).
- [Hyperliquid testnet](https://app.hyperliquid-testnet.xyz) - Testnet trading app; the [faucet](https://hyperliquid.gitbook.io/hyperliquid-docs/onboarding/testnet-faucet) sends 1,000 mock USDC to addresses that have deposited on mainnet.

## SDKs and libraries

The official Python SDK is listed under [Official](#official).

### Multi-language

- [CCXT](https://github.com/ccxt/ccxt) - Unified exchange library for JavaScript, TypeScript, Python, C#, PHP and Go, with a [Hyperliquid integration](https://docs.ccxt.com/#/exchanges/hyperliquid) named in the official API docs (MIT).
- [QuickNode hyperliquid-sdk](https://github.com/quiknode-labs/hyperliquid-sdk) - Community SDKs from QuickNode for Python, TypeScript, Rust and Go with one-call orders and HIP-3 and HIP-4 support; reads work on the public API, while order placement uses a QuickNode endpoint (MIT).

### TypeScript

- [nktkas/hyperliquid](https://github.com/nktkas/hyperliquid) - Typed SDK for Node.js, Deno, Bun and React Native that works with viem or ethers signers; named in the official API docs (MIT).
- [nomeida/hyperliquid](https://github.com/nomeida/hyperliquid) - SDK for the REST and WebSocket APIs in browsers and Node.js, with rate limiting and price and size formatting; named in the official API docs.

### Rust

- [ferrofluid](https://github.com/ControlCplusControlV/ferrofluid) - Thin-wrapper SDK with typed info, exchange and WebSocket providers and builder-fee support (MIT).
- [hypersdk](https://github.com/infinitefield/hypersdk) - SDK from Infinite Field for the HyperCore HTTP and WebSocket APIs, transfers and HyperEVM contracts, plus the `hypecli` command line; named in the official API docs (MPL-2.0).

### Go

- [go-hyperliquid](https://github.com/sonirico/go-hyperliquid) - Unofficial Go client for the REST and WebSocket APIs that follows the official Python SDK's design (MIT).

### C# and .NET

- [HyperLiquid.Net](https://github.com/JKorf/HyperLiquid.Net) - .NET client for the REST and WebSocket APIs with a client-side order book and rate limiting, published on NuGet (MIT).

### Java

- [hyperliquid-java-sdk](https://github.com/heiye115/hyperliquid-java-sdk) - Java 21 SDK on Maven Central with EIP-712 signing, API wallet support and auto-reconnecting WebSocket subscriptions (Apache-2.0).

### Solidity

- [hyper-evm-lib](https://github.com/hyperliquid-dev/hyper-evm-lib) - Library and Foundry test framework for HyperEVM contracts: CoreWriter actions, precompile reads and HyperEVM to HyperCore transfers, maintained by Obsidian Audits (MIT).

### Command line

- [hyperliquid-cli](https://github.com/chrisling-dev/hyperliquid-cli) - Terminal client built on nktkas/hyperliquid with orders, live position and price views, multiple accounts and JSON output (MIT).

## Trading bots and frameworks

### Open source

- [Chainstack hyperliquid-trading-bot](https://github.com/chainstacklabs/hyperliquid-trading-bot) - Extensible Python grid bot configured in YAML and set up to run on testnet first (Apache-2.0).
- [freqtrade](https://github.com/freqtrade/freqtrade) - Python bot framework with backtesting and Telegram or web UI control; trades Hyperliquid spot and futures through an API wallet, per its [exchange notes](https://www.freqtrade.io/en/stable/exchanges/#hyperliquid) (GPL-3.0).
- [hftbacktest](https://github.com/nkaz001/hftbacktest) - Tick-level backtester for HFT and market-making strategies that models queue position and latency, with a Hyperliquid data collector and converter (MIT).
- [Hummingbot](https://github.com/hummingbot/hummingbot) - Market-making and algo trading framework with Hyperliquid spot and perpetual [connectors](https://hummingbot.org/exchanges/hyperliquid/), including HIP-3 markets (Apache-2.0).
- [HyPaper](https://github.com/GigabrainGG/HyPaper) - Paper trading backend that mirrors Hyperliquid's info, exchange and WebSocket APIs, so a bot can test against it by changing its base URL, with no signing (MIT).
- [Jesse](https://github.com/jesse-ai/jesse) - Python framework for researching, backtesting and live trading strategies, with Hyperliquid on its [live trading list](https://docs.jesse.trade/docs/supported-exchanges) (MIT).
- [NautilusTrader](https://github.com/nautechsystems/nautilus_trader) - Event-driven trading engine in Rust with Python bindings, whose [Hyperliquid adapter](https://nautilustrader.io/docs/latest/integrations/hyperliquid/) covers live market data and order execution (LGPL-3.0).
- [OctoBot](https://github.com/Drakkar-Software/OctoBot) - Bot for grid, DCA, AI and TradingView strategies with backtesting; trades Hyperliquid spot through CCXT (GPL-3.0).
- [Passivbot](https://github.com/enarjord/passivbot) - Perpetual futures bot in Python and Rust that manages resting limit orders, with a backtester and optimizer; supports Hyperliquid (Unlicense).

### Hosted

- [Bitsgap](https://bitsgap.com/crypto-trading-bot/hyperliquid) - Hosted grid, DCA and COMBO bots that connect to a Hyperliquid account.
- [Katoshi](https://katoshi.ai) - Hosted algorithmic trading for Hyperliquid only: custom Rust bots, backtests and dedicated servers in Tokyo with logs and alerts.
- [pvp.trade](https://pvp.trade) - Telegram bot for trading Hyperliquid perps in group chats, with wallet tracking and copy trading.
- [WunderTrading](https://wundertrading.com/en/hyperliquid-trading-bot) - Hosted DCA, grid, signal and TradingView-alert bots for Hyperliquid.

## AI agents and MCP servers

- [Hyper Alpha Arena](https://github.com/HammerGPT/Hyper-Alpha-Arena) - Self-hosted platform where LLMs trade Hyperliquid and Binance futures, with a factor research engine and Hyperliquid testnet paper trading (Apache-2.0).
- [HyperGrok Trading Desk](https://github.com/galleonlabs/hypergrok-trading-desk) - Agent roles and skills for Grok Bot, Claude Code, Cursor and Codex that research Hyperliquid on public data with no keys; trading needs your own trade-only API wallet and approval of each trade (MIT).
- [Hyperliquid Docs MCP server](https://hyperliquid.gitbook.io/hyperliquid-docs/~gitbook/mcp) - Official MCP endpoint for searching and reading the Hyperliquid docs from an AI agent; add the URL to any MCP client.
- [Ironflow MCP](https://github.com/ironflowsh/mcp) - Hosted MCP server at `mcp.ironflow.sh` for Hyperliquid market data, wallet analytics, read-only SQL and liquidation alerts; keyless use has lower rate limits (MIT).
- [Keel](https://github.com/keel-trade/keel-trade) - CLI and stdio MCP server for composing and backtesting Hyperliquid perp strategies on historical data; live trading runs in Keel's web app (MIT).
- [NOFX](https://github.com/NoFxAiOS/nofx) - Self-hosted AI trading system for Hyperliquid, Binance, OKX and Bitget that drafts trade plans for you to approve, or runs a strategy continuously in Autopilot mode (AGPL-3.0).
- [perp-cli](https://github.com/hypurrquant/perp-cli) - Command line, MCP server and agent skill for perps on Hyperliquid (including HIP-3 markets) and other DEXs, with market data, funding comparisons and execution with dry runs (MIT).
- [Senpi](https://senpi.ai) - Non-custodial AI trading agent for Hyperliquid that codes your strategy and runs it 24/7, each strategy on its own wallet with a ratcheting stop; needs a Senpi account (free trial, then a paid plan).
- [senpi-plugin](https://github.com/Senpi-ai/senpi-plugin) - Connects Claude Code, Claude, ChatGPT, Codex, Cursor, Grok and Hermes Agent to Senpi's Hyperliquid research tools through the hosted, read-only MCP server at `mcp.senpi.ai`, documented in [senpi-mcp](https://github.com/Senpi-ai/senpi-mcp); sign-in to Senpi required (Apache-2.0).
- [senpi-skills](https://github.com/Senpi-ai/senpi-skills) - Open-source agent skills and 140+ strategy templates for Hyperliquid; live trading runs on Senpi's hosted runtime and needs a Senpi account (MIT).
- [Superior Trade Terminal](https://github.com/Superior-Trade/trading-terminal) - Self-hosted AI trading terminal for Hyperliquid: sketch a path on the chart and get a setup with entry, stop and target plus a generated Freqtrade strategy (Apache-2.0); agent skills for Superior Trade's API are in [superior-skills](https://github.com/Superior-Trade/superior-skills) (MIT).

## Copy trading and trader research

- [Arco](https://arco.so) - Real-time screener of active Hyperliquid traders with copy trading.
- [CoinGlass Hyperliquid whale tracker](https://www.coinglass.com/hyperliquid) - Live whale positions, long and short split, a liquidation price map and a whale leaderboard.
- [Coinpilot](https://coinpilot.com) - iOS and Android app for copying Hyperliquid perp traders from a self-custodial wallet with risk limits.
- [Hyperdash](https://hyperdash.com) - Trading and research platform where you can follow traders and [copy their trades](https://hyperdash.com/copytrading), plus a [Data API](https://hyperdash.com/products/data/api) and MCP server for trades, order books, liquidations, funding and wallet history.
- [Hyperliquid leaderboard](https://app.hyperliquid.xyz/leaderboard) - Official ranking of accounts by PnL, ROI and volume over a day, week, month or all time, with account value.
- [Hyperliquid vaults](https://app.hyperliquid.xyz/vaults) - Official list of vaults, including the protocol vault HLP; the docs now call HyperCore vaults legacy and point new vaults to HyperEVM.
- [HyperTracker](https://hypertracker.io) - Wallet and whale tracker for Hyperliquid perp positions, with smart-money follows and an API.
- [Nansen](https://nansen.ai/hyperliquid) - Smart Money labels and wallet tracking for Hyperliquid, with perps trading and HYPE staking in the Nansen app.
- [Senpi traders](https://senpi.ai/traders) - Free page, no account needed, showing where Hyperliquid's top traders and biggest whales are positioned.

## Analytics and data

### Explorers

- [Flowscan](https://www.flowscan.xyz) - Real-time explorer for Hyperliquid L1 blocks, transactions and addresses.
- [HyperEVMScan](https://hyperevmscan.io) - Etherscan's explorer for HyperEVM transactions, addresses and tokens.
- [Hyperliquid explorer](https://app.hyperliquid.xyz/explorer) - Official explorer for HyperCore blocks, transactions and addresses.
- [Hyperscan](https://hyperscan.com) - HyperEVM explorer from hl.eco and QuickNode that also shows CoreWriter actions and HyperCore to HyperEVM flows.
- [HypurrScan](https://hypurrscan.io) - Community-built HyperCore explorer, listed in the official Builder Tools.

### Dashboards

- [ASXN Hyperscreener](https://hyperscreener.asxn.xyz/home) - Real-time dashboard for perps, spot, HIP-3 markets, HyperEVM, revenue, builder codes and top traders; `stats.hyperliquid.xyz` now redirects here.
- [DefiLlama](https://defillama.com/protocol/hyperliquid) - Hyperliquid TVL, perp volume, open interest, fees, revenue (including builder code fees) and an income statement.
- [Dune](https://dune.com/blockchains/hyperevm) - HyperEVM datasets you can query with SQL, listed in the official Builder Tools.
- [Senpi assets](https://senpi.ai/assets) - Free page, no account needed, with every Hyperliquid perp and Senpi's read on it.

### Data APIs

- [0xArchive](https://0xarchive.io) - Historical and live Hyperliquid and Lighter market data by API, WebSocket and Parquet export, with an API key; its open-source [0xarchive-quant](https://github.com/0xArchiveIO/0xarchive-quant) plugin runs backtests from a coding agent (MIT).
- [Bitquery](https://docs.bitquery.io/docs/perpetuals/hyperliquid) - GraphQL and WebSocket API for Hyperliquid trades, orders, liquidations and prices.
- [Hydromancer](https://hydromancer.xyz) - REST and WebSocket data API with L2 and L4 order book feeds and historical data, listed in the official Builder Tools.
- [HypeDexer](https://hypedexer.com) - Data and node services from validator Enigma: indexed fills back to January 2024, archive RPC, live streams, node peering and an MCP server.
- [Hyperliquid historical data](https://hyperliquid.gitbook.io/hyperliquid-docs/historical-data) - Official requester-pays S3 buckets with L2 book snapshots, asset contexts, node fills and explorer blocks.
- [Senpi market data JSON](https://senpi.ai/resources/learn/hyperliquid-market-data-json) - Free, key-less JSON for every Hyperliquid asset at `senpi.ai/assets.json` and `senpi.ai/assets/<symbol>/data.json`.
- [Tardis.dev](https://docs.tardis.dev/historical-data-details/hyperliquid) - Tick-level historical Hyperliquid market data in the WebSocket API's own format; first-of-month CSV files download without a key.

## Infrastructure

### Nodes

- [Hyperliquid node](https://github.com/hyperliquid-dex/node) - Official software for running a non-validating node or a validator, with flags to write fills, order statuses and raw book diffs and to serve EVM RPC (Apache-2.0).
- [nanoreth](https://github.com/hl-archive-node/nanoreth) - HyperEVM archive node based on reth, referenced in the official Builder Tools.
- [order_book_server](https://github.com/hyperliquid-dex/order_book_server) - Local WebSocket server that serves `l2Book`, `trades` and a full `l4Book` from your own non-validating node, published under hyperliquid-dex as a standalone project.

### RPC and data endpoints

- [Alchemy](https://www.alchemy.com/hyperevm) - HyperEVM RPC, APIs and account abstraction.
- [Chainstack](https://chainstack.com/build-better-with-hyperliquid/) - HyperEVM and HyperCore RPC, archive data, dedicated nodes and a [testnet HYPE faucet](https://faucet.chainstack.com/hyperliquid-testnet-faucet).
- [Dwellir](https://www.dwellir.com/networks/hyperliquid) - HyperEVM JSON-RPC, the HyperCore Info API, an order book WebSocket and gRPC streams.
- [HyperEVM public RPC](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/hyperevm/json-rpc) - Official endpoint at `rpc.hyperliquid.xyz/evm` (chain ID 999) and the JSON-RPC methods it supports.
- [HypeRPC](https://hyperpc.app) - RPC and node infrastructure dedicated to Hyperliquid.
- [QuickNode](https://www.quicknode.com/chains/hyperliquid) - HyperEVM RPC and HyperCore data over JSON-RPC, WebSockets, gRPC and Streams.

### Indexing

- [Envio](https://envio.dev/chains/hyperliquid) - HyperIndex indexer that turns HyperEVM contract events into a real-time API.
- [Goldsky](https://docs.goldsky.com/chains/hyperevm) - Subgraphs, Turbo pipelines and Edge RPC for HyperEVM mainnet and testnet.
- [SQD](https://docs.sqd.dev/en/portal/hyperliquid/overview) - Streams HyperCore fills and HyperEVM data over HTTP, filtered by user or asset.

### Bridges

- [Unit](https://hyperunit.xyz) - Deposits and withdrawals of native BTC, ETH, SOL and other assets as Hyperliquid spot assets.

## Learning

- [API wallets and nonces](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/nonces-and-api-wallets) - How API (agent) wallets sign for a master account or sub-account, how nonces work, and why account queries need the account's own address.
- [Builder codes](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/builder-codes) - How apps charge a fee on orders they send for you, the maximum fee you approve, and the caps for perps and spot.
- [Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding) - How the hourly funding rate combines a fixed interest component with a premium, and which side pays.
- [HIP-3: builder-deployed perpetuals](https://hyperliquid.gitbook.io/hyperliquid-docs/hyperliquid-improvement-proposals-hips/hip-3-builder-deployed-perpetuals) - How permissionless perp markets work, what the deployer runs, and how to trade them through the same API.
- [HIP-4: outcome markets](https://hyperliquid.gitbook.io/hyperliquid-docs/hyperliquid-improvement-proposals-hips/hip-4-outcome-markets) - Fully collateralized contracts that settle within a fixed range, used for prediction markets, with no leverage or liquidations.
- [HypurrCollective ecosystem projects](https://www.hypurr.co/ecosystem-projects) - Community directory of projects on Hyperliquid and HyperEVM, filterable by category.
- [Rate limits and user limits](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/rate-limits-and-user-limits) - Per-IP request weights and per-address limits to plan a bot around.
- [Tick and lot size](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/tick-and-lot-size) - Price and size precision rules (significant figures and `szDecimals`) that every order must meet.

## Contributing

Additions and fixes are welcome, one entry per pull request. Read [CONTRIBUTING.md](CONTRIBUTING.md) for the format and inclusion rules.

Risk note: leveraged trading can lose your whole margin fast and nothing here is investment advice, so check each tool's custody, API wallet permissions and fees before you connect a wallet.
