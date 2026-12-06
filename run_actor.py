#!/usr/bin/env python3
"""Run an Apify Actor synchronously and print its dataset items as JSON.

Usage:
    export APIFY_TOKEN=...            # never hard-code the token
    python run_actor.py <actor-id> '<json input>' [--max-cost USD] [--dry-run]

Example:
    python run_actor.py brainsower~hacker-news-watch '{"lists": ["show"], "minPoints": 100}'

Standard library only (Python 3.8+). Runs are billed to the Apify account that owns the token.
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.apify.com/v2/acts/{actor}/run-sync-get-dataset-items"


def build_request(actor, actor_input, token, max_cost=None):
    params = {"format": "json"}
    if max_cost is not None:
        params["maxTotalChargeUsd"] = str(max_cost)  # cap for pay-per-event Actors
    url = API.format(actor=urllib.parse.quote(actor, safe="~")) + "?" + urllib.parse.urlencode(params)
    return urllib.request.Request(
        url,
        data=json.dumps(actor_input).encode("utf-8"),
        method="POST",
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {token}"},
    )


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("actor", help="Actor id, e.g. brainsower~rss-atom-monitor")
    p.add_argument("input", nargs="?", default="{}", help="Actor input as a JSON string")
    p.add_argument("--max-cost", type=float, default=None, help="Maximum cost of the run in USD")
    p.add_argument("--dry-run", action="store_true", help="Print the request without sending it")
    args = p.parse_args(argv)

    try:
        actor_input = json.loads(args.input)
    except json.JSONDecodeError as e:
        p.error(f"input is not valid JSON: {e}")

    token = os.environ.get("APIFY_TOKEN", "")
    if args.dry_run:
        req = build_request(args.actor, actor_input, "<APIFY_TOKEN>", args.max_cost)
        print(req.get_method(), req.full_url)
        print(json.dumps(actor_input, indent=2))
        return 0
    if not token:
        print("Set the APIFY_TOKEN environment variable first.", file=sys.stderr)
        return 2

    req = build_request(args.actor, actor_input, token, args.max_cost)
    try:
        # Synchronous runs wait up to 300 s; for longer jobs, start a run and poll it instead.
        with urllib.request.urlopen(req, timeout=320) as resp:
            items = json.load(resp)
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:500]}", file=sys.stderr)
        return 1
    except urllib.error.URLError as e:
        print(f"Network error: {e.reason}", file=sys.stderr)
        return 1

    json.dump(items, sys.stdout, indent=2, ensure_ascii=False)
    print()
    print(f"{len(items)} item(s)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
