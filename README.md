# Telegram channel scraper examples (no Telegram account)

Two ways to read posts from a **public** Telegram channel as data.

| File | What it is | Cost |
|---|---|---|
| [`diy_tme_preview.py`](diy_tme_preview.py) | Reads one page of Telegram's own web preview, `t.me/s/<channel>` (about 20 posts), with an optional keyword. | Free |
| [`apify_telegram.py`](apify_telegram.py) | Calls the hosted [Telegram Scraper on Apify](https://apify.com/johnveds15/telegram-channel-scraper): paging, view counts as numbers, keyword search, monitor mode. | $2 per 1,000 posts |

I wrote the Apify Actor, so weigh the second row with that in mind. If one page of recent posts is enough, the free script is all you need.

```bash
pip install requests beautifulsoup4
python diy_tme_preview.py durov            # newest page, newest first
python diy_tme_preview.py durov stickers   # Telegram's in-channel search

export APIFY_TOKEN=...                     # your Apify API token
python apify_telegram.py durov premium     # at most 5 posts
```

## Monitoring channels for keywords

Run the Actor on a schedule with monitor mode on, and each run returns only posts newer than the last one it delivered:

```json
{
  "channels": ["telegram", "durov"],
  "keywords": ["premium", "stickers"],
  "onlyNew": true,
  "maxMessagesPerChannel": 200
}
```

## Use it from an AI assistant (MCP)

Apify's hosted MCP server exposes the Actor as a tool, so an MCP client can fetch channel posts when you ask it to. You need an Apify account and API token; runs are billed to that account at the same $2 per 1,000 posts.

Server URL (remote, streamable HTTP):

```
https://mcp.apify.com/?tools=johnveds15/telegram-channel-scraper
```

Claude Code:

```bash
claude mcp add --transport http telegram-scraper \
  "https://mcp.apify.com/?tools=johnveds15/telegram-channel-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

Other clients that accept a remote server with a request header take the same URL and `Authorization: Bearer <token>` header.

## Limits (both methods)

- Public channels only. Private channels, invite links and groups have no web preview.
- Keyword search works inside the channels you name; it does not search all of Telegram.
- Comments are not on the preview page.
- Posts can contain personal data. Make sure your use has a lawful basis where you operate.
