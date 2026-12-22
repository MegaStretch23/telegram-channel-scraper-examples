#!/usr/bin/env python3
"""Read one page (about 20 posts) of a public Telegram channel from its web preview (t.me/s/<channel>). No account.

  pip install requests beautifulsoup4
  python diy_tme_preview.py durov [keyword]
"""
import sys

import requests
from bs4 import BeautifulSoup


def posts(channel, keyword=None):
    params = {"q": keyword} if keyword else None
    r = requests.get(f"https://t.me/s/{channel}", params=params, timeout=30)
    r.raise_for_status()
    for msg in BeautifulSoup(r.text, "html.parser").select("div.tgme_widget_message[data-post]"):
        text = msg.select_one(".tgme_widget_message_text")
        views = msg.select_one(".tgme_widget_message_views")
        when = msg.select_one("time[datetime]")
        yield {
            "url": f"https://t.me/{msg['data-post']}",
            "date": when["datetime"] if when else None,
            "views": views.get_text(strip=True) if views else None,
            "text": text.get_text("\n", strip=True) if text else "",
        }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for p in reversed(list(posts(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))):
        print(p["date"], p["views"], p["url"], p["text"][:80].replace("\n", " "))
