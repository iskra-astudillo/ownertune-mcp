# OwnerTune tools for AI assistants

Free, read-only tools for people who run a small business, in one hosted [MCP](https://modelcontextprotocol.io) server. Connect it to Claude, Cursor or VS Code and ask in plain words: check my website, estimate a loan payment, what does a new roof cost in my ZIP code.

No account and no key. We make [OwnerTune](https://ownertune.com/); this repository holds the setup lines and working examples. The server itself is hosted, its code is not here.

```
https://mcp.ownertune.com/mcp
```

## Connect it

**Claude Code**

```bash
claude mcp add --transport http ownertune https://mcp.ownertune.com/mcp
```

**Cursor** (`.cursor/mcp.json`)

```json
{ "mcpServers": { "ownertune": { "url": "https://mcp.ownertune.com/mcp" } } }
```

**VS Code** (`.vscode/mcp.json`)

```json
{ "servers": { "ownertune": { "type": "http", "url": "https://mcp.ownertune.com/mcp" } } }
```

Then ask, for example:

- "Audit mybakery.com and tell me the three fixes to do first."
- "What is the monthly payment on $80,000 over 7 years at 9%?"
- "I refinance $240,000 from 7.1% to 6.2% with $5,000 closing costs. When do I break even?"

## The tools

| Job | Tools |
|---|---|
| Website | `run_audit` (20 on-page checks with a fix for each miss), `scan_domain` (HTTPS, security headers, SPF, DMARC, CAA, DNSSEC) |
| Money | `calculate_loan_payment`, `refinance_break_even`, `estimate_affordability`, `taxmeup_tax_scenario` |
| Building work | `contractor_project_types`, `contractor_typical_cost` (low, typical and high price by US ZIP code) |
| Posting | `distribute_preview` (does the draft fit each network) |
| Starting up | `check_state_availability`, `list_markets`, `get_requirements` |
| Software | `holdthewheel_cost_model`, `cloudhosting_preview_deploy` (dry run only) |
| Not sure | `find_business_tool` (say what you need done, get matching pages) |

## Use it from a script

Python 3.8 or newer, nothing to install.

```bash
python3 examples/client.py                                             # list the tools
python3 examples/client.py scan_domain '{"domain": "example.com"}'     # call one
python3 examples/site_check.py example.com example.org                 # one line per site
```

`site_check.py` exits 1 when a site could not be checked, so you can put it in cron or a CI job. `client.py` is a complete small client for any MCP server that speaks streamable HTTP: change `URL` and it works elsewhere.

## Good to know

- The numbers are estimates for planning. They are not tax, legal or lending advice, and not a quote.
- The tools only read. None of them posts, buys, books or changes anything.
- What you send (a domain, an amount, a ZIP code) goes to our server to work out the answer. Do not send personal data; no tool needs it.
- `scan_domain` is passive: normal page requests and public DNS. It also lists registered lookalike names, which may belong to unrelated businesses.

Something wrong or missing? Open an issue with the tool name and what you sent.

## Licence

MIT for the examples. See [LICENSE](LICENSE).
