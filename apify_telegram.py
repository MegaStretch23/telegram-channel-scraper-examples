#!/usr/bin/env python3
"""Same job through the hosted Actor: paging, numbers as numbers, keyword search and monitor mode.

  pip install requests
  APIFY_TOKEN=... python apify_telegram.py durov [keyword]

Paid: $2 per 1,000 posts delivered. This example asks for at most 5 posts.
"""
import os
import sys

import requests

ACTOR = "johnveds15~telegram-channel-scraper"


def run(channel, keyword=None, limit=5):
    body = {"channels": [channel], "maxMessagesPerChannel": limit}
    if keyword:
        body["keywords"] = [keyword]
    r = requests.post(
        f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items",
        headers={"Authorization": f"Bearer {os.environ['APIFY_TOKEN']}"},
        json=body,
        timeout=310,
    )
    r.raise_for_status()
    return r.json()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for row in run(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None):
        print(row["date"], row["views"], row["url"], (row.get("text") or "")[:80].replace("\n", " "))
