#!/usr/bin/env python3
"""One line per website: page score, security checks passed, and the first thing to fix.

  python3 examples/site_check.py example.com example.org

Exit code 1 when a site could not be checked, so it can run in cron or CI. Standard library only.
"""
import json
import sys

from client import rpc


def tool(name, domain):
    result = rpc("tools/call", {"name": name, "arguments": {"domain": domain}})
    text = result["content"][0]["text"]
    if result.get("isError"):
        raise ValueError(text[:120])
    return json.loads(text)


def main(domains):
    if not domains:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    bad = 0
    for d in domains:
        try:
            page, sec = tool("run_audit", d), tool("scan_domain", d)
            first = page["failing"][0]["element"] if page["failing"] else "nothing"
            print("%-28s page %s/%s   security %s/%s   fix first: %s" % (
                d, page["score"], page["max"], sec["passed"], sec["graded"], first))
        except (OSError, ValueError, KeyError, IndexError) as err:
            bad = 1
            print("%-28s could not be checked: %s" % (d, err))
    return bad


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
