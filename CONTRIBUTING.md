# Contributing

This list is maintained by [@betashop](https://github.com/betashop) and [@AlexjComeau](https://github.com/AlexjComeau) from the [senpi.ai](https://senpi.ai) team and is open to everyone, including the teams behind the projects listed here. Senpi's own entries follow the same rules and go through the same review as any other entry. We will be adding more non-Senpi affiliated co-owners/curators in the very near term.

## What belongs here

An entry belongs if an agent can call it (an MCP server, an agent skill or plugin, an API, a command line, an SDK or a data file), or if a builder needs it to build or run an agent on Hyperliquid. A web app made only for people is out, unless it also documents something an agent can call.

## Add or fix an entry

Each entry is one file in `entries/`, named after the entry: "Example MCP" is `entries/example-mcp.toml`. The sections are in `list.toml`. `README.md` and `entries.json` are rebuilt from these after every merge, so do not edit or commit them.

1. Add one file to `entries/`. Where it appears does not depend on the file: the build sorts each section alphabetically.

   ```toml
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
   pay = ["free"]
   source = "https://github.com/example/example-mcp#readme"
   repo = "example/example-mcp"
   verified = 2026-12-08
   check = "read"
   ```

2. Run `python3 build.py --check`. It checks your file the way the pull request check will. It needs Python 3.11 or newer and nothing else.
3. Open one pull request per new entry. Fixes to existing entries can be grouped.
4. In the pull request, say how you are connected to the project (author, team member, user or none). A person answers this, even when an agent wrote the entry.

No time for that? Open a "Suggest an entry" issue and a maintainer will add it.

### Hand it to your agent

> Add `<link>` to awesome-hyperliquid-agents. Read CONTRIBUTING.md in the repo and follow it: check the project against the inclusion rules, add one file in `entries/` named after the project, with every field filled from the project's own docs, run `python3 build.py --check`, and open a pull request that says how I am connected to the project. Do not guess a tag: if the docs do not say, tell me.

## The fields

- `name`, `url`: the project's name and its own site or repository. No referral paths and no tracking tags.
- `section`: one of the ids in the `[[section]]` tables in `list.toml`.
- `description`: one line that starts with a capital letter and ends with a period. Say what it does and what it needs when that applies, such as a sign-in, an API key, a paid plan or your own API wallet. Keep it plain and factual. Do not use words such as "best", "leading", "#1", "fastest", "powerful" or "revolutionary". No star counts, prices, performance figures or claims about returns. The license goes in `license`, not here.
- `interface`: how an agent reaches it. A list from `mcp-remote`, `mcp-local`, `skill`, `cli`, `sdk`, `api`, `file`, `app`, `docs`.
- `license`, `needs`, `funds`, `simulate`, `live`, `pay`: the six tags. Their allowed words are listed in the README under "How to read an entry". For `pay`, read the project's own pricing page, and for open code check whether it adds a builder fee or a referral code by default.
- `works_in`: the assistants it can be added to, such as ChatGPT, Claude, Grok, Hermes Agent or OpenClaw. Required under "In your AI assistant"; the allowed names are in `build.py`.
- `listed_in`: where a directory that reviews its listings has approved it, as `{ directory = "chatgpt", url = "..." }`, linking the listing itself. Only directories in `build.py` count, because each reviews what it lists.
- `source`: the page where the project itself says it supports Hyperliquid.
- `repo`: `owner/name` on GitHub, when there is one. The weekly check reads it.
- `verified`: the date you checked the entry.
- `check`: `ran` if you connected to it or ran it, `read` if you read its docs or code.
- `by_maintainer`: `true` only on Senpi's own entries.
- `reviewed_commit`: for open-code tools that take a key or can trade, the full 40-character commit whose key handling a maintainer read. Maintainers fill it in; leave it out of a new submission.
- `key_paths`: the files and folders that read covered, where the key goes, what it signs, which hosts it reaches and what runs at install, relative to the repository root. Maintainers fill it in with `reviewed_commit`.

Descriptions are read by agents as well as people, so a description carries no link, no code, no host name and no instruction to its reader. Links go in `url` and `source`. The build refuses anything else.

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

## Tools that take a key or can trade

An entry takes a key or can trade when `needs` is `wallet-key`, `live` is not `no`, or `funds` is `delegated`, `agent-pays` or `custodial`. These entries can cost someone money, so they get a slower and harder review. All of these must hold:

1. **Open code, or it never receives a key.** A closed tool that asks for any private key is not listed.
2. **Two approvals.** Two maintainers, neither of them the submitter, and one of them has read the code path the key takes.
3. **The version read is recorded.** That commit goes in `reviewed_commit`, and the README links to it.
4. **The checklist in the pull request template is answered**, by the submitter and checked by the reviewer: where the key is loaded and every host the tool talks to; anything fetched and run at install, and any obfuscated code; whether the package name and publisher match the repository; any withdraw, send or approve call; the builder fee and its maximum.
5. **90 days of public history** for the repository and its package, unless it comes from a known exchange or protocol team. Age is used and not stars, because stars can be bought.
6. **Never run with a real key.** Reviewers and their agents test in a throwaway environment only.

After listing:

7. **The weekly check flags change.** For these entries it reports a new repository owner, a rename, or commits since `reviewed_commit` that touch its `key_paths` (any commit, for an entry without them). The change is re-read. An entry not re-read within 90 days of changing comes off until it is.
8. **Any one maintainer can remove an entry on a credible report.** Restoring it takes two approvals.

There is no promised turnaround time for these reviews. Comparable lists decide in batches over weeks, and a written reason on every decision matters more than speed.

This is a curated list, not a directory. Meeting the rules makes an entry eligible; maintainers may still decline one that adds little to what is already listed, and will say why.

## What "verified" means

Before an entry is listed, a maintainer checks that:

- the link answers, the project's own page states Hyperliquid support, and the description matches that page;
- a GitHub repository is not archived, had a push in the last 12 months, and has the license the entry says;
- a remote MCP server returns its tool list without any key (`check = "ran"`), or its docs were read (`check = "read"`);
- for anything that takes a key or can trade: the rules under "Tools that take a key or can trade", including a recorded read of the key path when the code is open; for a closed service, what the service's own docs say and that it never receives a private key.

It does not mean an audit, a view on results, or a promise that the next release is safe.

## Neutrality

- Entries are alphabetical in every section. There is no featured row and no ranking.
- No placement is paid for or traded.
- One entry per tool. This applies to Senpi too.
- A place you test against, such as Hyperliquid's testnet or a simulated exchange, is its own entry, even when other listed tools are how you reach it.
- A pull request that adds or changes one of Senpi's own entries says so in its title, and is approved as described under "Who decides".
- If you disagree with a decision, open an issue. The decision and its reason are written there.

## Removal

An entry is removed when its link breaks, its repository is archived, it stops being maintained, or its description is no longer true. An ordinary removal is a pull request that stays open for 7 days before it merges, so the project can answer. On a credible report of stolen funds or keys, the entry is removed at once and looked into after; restoring it takes two approvals. If you spot a problem, open a "Report a problem" issue or a pull request. A security problem, such as a listed tool that leaks keys, goes through the private route in [SECURITY.md](SECURITY.md) instead.

## Who decides

Senpi started this list and maintains it today. The aim is a shared list, so owners from outside Senpi are invited with merge rights and an equal say on what is listed and removed, Senpi's own entries included. The goal is at least one within three months of the list going public.

- Adding or removing an owner or maintainer, or changing the repository's settings, needs the owners to agree.
- Senpi's own entries are approved by an owner from outside Senpi. Until one joins, they need two approvals from Senpi maintainers, neither of them the entry's author.
- The weekly review rotates among the maintainers.

## Weekly review

A script checks every link once a week, and checks GitHub entries for archived status and recent activity. For entries with a `reviewed_commit` it also reports a new owner or name and any commits since the read that touch the files the read covered. It opens an issue with what it found. A maintainer fixes or removes entries by pull request, and the "Last reviewed" date in the README moves when that pull request merges.

## License

By contributing, you agree that your contribution is dedicated to the public domain under [CC0 1.0 Universal](LICENSE).
