# Contributing

This list is maintained by Senpi ([senpi.ai](https://senpi.ai)) and is open to everyone, including the teams behind the projects listed here. Senpi's own entries follow the same rules and go through the same review as any other entry.

## What belongs here

An entry belongs if an agent can call it (an MCP server, an agent skill or plugin, an API, a command line, an SDK or a data file), or if a builder needs it to build or run an agent on Hyperliquid. A web app made only for people is out, unless it also documents something an agent can call.

## Add or fix an entry

`entries.toml` is the only file to edit. `README.md` and `entries.json` are generated from it.

1. Add one `[[entry]]` block to `entries.toml`. Order does not matter: the build sorts each section alphabetically.

   ```toml
   [[entry]]
   name = "Example MCP"
   url = "https://github.com/example/example-mcp"
   section = "mcp-data"
   description = "Hosted MCP server for Hyperliquid funding and open interest history."
   interface = ["mcp-remote"]
   license = "MIT"
   needs = "nothing"
   funds = "none"
   simulate = []
   live = "no"
   source = "https://github.com/example/example-mcp#readme"
   repo = "example/example-mcp"
   verified = 2026-12-08
   check = "read"
   ```

2. Run `python3 build.py`. It checks the data file and rewrites `README.md` and `entries.json`. It needs Python 3.11 or newer and nothing else.
3. Open one pull request per new entry. Fixes to existing entries can be grouped.
4. In the pull request, say how you are connected to the project (author, team member, user or none).

No time for that? Open a "Suggest an entry" issue and a maintainer will add it.

### Hand it to your agent

> Add `<link>` to awesome-hyperliquid-agents. Read CONTRIBUTING.md in the repo and follow it: check the project against the inclusion rules, write one `[[entry]]` block in `entries.toml` with every field filled from the project's own docs, run `python3 build.py`, and open a pull request that says how I am connected to the project. Do not guess a tag: if the docs do not say, tell me.

## The fields

- `name`, `url`: the project's name and its own site or repository. No referral paths and no tracking tags.
- `section`: one of the ids in the `[[section]]` tables at the top of `entries.toml`.
- `description`: one line that starts with a capital letter and ends with a period. Say what it does and what it needs when that applies, such as a sign-in, an API key, a paid plan or your own API wallet. Keep it plain and factual. Do not use words such as "best", "leading", "#1", "fastest", "powerful" or "revolutionary". No star counts, prices, performance figures or claims about returns. The license goes in `license`, not here.
- `interface`: how an agent reaches it. A list from `mcp-remote`, `mcp-local`, `skill`, `cli`, `sdk`, `api`, `file`, `app`, `docs`.
- `license`, `needs`, `funds`, `simulate`, `live`: the five tags. Their allowed words are listed in the README under "How to read an entry".
- `source`: the page where the project itself says it supports Hyperliquid.
- `repo`: `owner/name` on GitHub, when there is one. The weekly check reads it.
- `verified`: the date you checked the entry.
- `check`: `ran` if you connected to it or ran it, `read` if you read its docs or code.
- `by_maintainer`: `true` only on Senpi's own entries.

## Inclusion rules

An entry is accepted when all of these are true:

- **Callable.** It passes the test under "What belongs here".
- **Live.** The link works today and the product or code does what the entry says.
- **Maintained.** It had a commit, release or product update in the last 12 months, or it is stable reference material such as a protocol document.
- **Real.** It is open source under a recognized license, or it is a product people can use today. Waitlists and "coming soon" pages are not accepted.
- **Hyperliquid support is stated.** The project's own site, docs or README says it supports Hyperliquid.
- **No referral or affiliate links.** No invite codes, referral paths or tracking tags in any link.
- **No token promotion.** No token sales, airdrop campaigns or points-farming pitches.
- **No risky distribution.** No downloads of closed-source executables, and nothing that asks you to paste a seed phrase or a main-wallet private key into a website.
- **Trading tools have an owner.** A tool that can place trades is listed only if its code is open, or its operator is a named company that can be reached.
- **No plain copies.** A wrapper over Hyperliquid's public info API is listed only if it adds something it states, such as a hosted endpoint, history, wallet analytics, alerts or limits.

This is a curated list, not a directory. Meeting the rules makes an entry eligible; maintainers may still decline one that adds little to what is already listed, and will say why.

## What "verified" means

Before an entry is listed, a maintainer checks that:

- the link answers, the project's own page states Hyperliquid support, and the description matches that page;
- a GitHub repository is not archived, had a push in the last 12 months, and has the license the entry says;
- a remote MCP server returns its tool list without any key (`check = "ran"`), or its docs were read (`check = "read"`);
- for anything where `funds` is not `none`: if the code is open, where the key is loaded and where it is sent; if it is closed, what the service's own docs say.

It does not mean an audit, a view on results, or a promise that the next release is safe.

## Neutrality

- Entries are alphabetical in every section. There is no featured row and no ranking.
- No placement is paid for or traded.
- One entry per tool. This applies to Senpi too.
- A pull request that adds or changes one of Senpi's own entries says so in its title.
- If you disagree with a decision, open an issue. The decision and its reason are written there.

## Removal

An entry is removed when its link breaks, its repository is archived, it stops being maintained, or its description is no longer true. On a credible report of stolen funds or keys, the entry is removed first and looked into after. If you spot a problem, open a "Report a problem" issue or a pull request.

## Weekly review

A script checks every link once a week, and checks GitHub entries for archived status and recent activity. It opens an issue with what it found. A maintainer fixes or removes entries by pull request, and the "Last reviewed" date in the README moves when that pull request merges.

## License

By contributing, you agree that your contribution is dedicated to the public domain under [CC0 1.0 Universal](LICENSE).
