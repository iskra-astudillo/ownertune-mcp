#!/usr/bin/env python3
"""Call the OwnerTune tool server from plain Python. Standard library only, no key.

  python3 examples/client.py                                   list the tools
  python3 examples/client.py scan_domain '{"domain": "example.com"}'   call one tool
"""
import json
import sys
import urllib.request

URL = "https://mcp.ownertune.com/mcp"


def rpc(method, params=None):
    body = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), method="POST", headers={
        "User-Agent": "ownertune-example/1.0",
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
    })
    with urllib.request.urlopen(req, timeout=60) as r:
        text = r.read().decode()
    # A streamable HTTP server may answer as plain JSON or as one server-sent event.
    if not text.lstrip().startswith("{"):
        text = next(line[5:] for line in text.splitlines() if line.startswith("data:"))
    msg = json.loads(text)
    if "error" in msg:
        raise SystemExit("server error: " + msg["error"].get("message", "unknown"))
    return msg["result"]


def main(argv):
    if not argv:
        for t in rpc("tools/list")["tools"]:
            args = ", ".join(t.get("inputSchema", {}).get("properties", {}))
            print("%s(%s)\n    %s" % (t["name"], args, t["description"].split(". ")[0]))
        return 0
    args = json.loads(argv[1]) if len(argv) > 1 else {}
    result = rpc("tools/call", {"name": argv[0], "arguments": args})
    for part in result.get("content", []):
        print(part.get("text", ""))
    return 1 if result.get("isError") else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
