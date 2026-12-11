# apify-actor-client-python

A minimal, **dependency-free** Python script that runs an [Apify](https://apify.com?fpr=2vk49s) Actor and prints its results as JSON. Standard library only (Python 3.8+).

## Usage

```bash
export APIFY_TOKEN=...   # Apify Console > Settings > API & Integrations
python run_actor.py brainsower~hacker-news-watch '{"lists": ["show"], "minPoints": 100}' --max-cost 0.05 > stories.json
```

Check what would be sent, without a token and without any cost:

```bash
python run_actor.py brainsower~rss-atom-monitor '{"feeds": ["https://blog.rust-lang.org/feed.xml"]}' --dry-run
```

Run the tests: `python -m unittest`.

For a full-featured client, use the official [apify-client](https://pypi.org/project/apify-client/) package.

## Actors you can try

| Actor id | What it returns | Tutorial |
|---|---|---|
| `brainsower~sitemap-url-inventory-diff` | All URLs of a site, or only added/removed ones | [guide](https://brainsower.github.io/tutorials/sitemap-url-inventory-diff/) |
| `brainsower~rss-atom-monitor` | New RSS/Atom items as JSON | [guide](https://brainsower.github.io/tutorials/rss-to-json-new-items/) |
| `brainsower~hacker-news-watch` | New Hacker News stories by keyword or domain | [guide](https://brainsower.github.io/tutorials/hacker-news-alerts/) |
| `brainsower~pdf-to-text-markdown` | PDF pages as text and Markdown (OCR) | [guide](https://brainsower.github.io/tutorials/pdf-to-markdown-for-llm/) |
| `brainsower~eu-tenders-ted-monitor` | EU tender notices from the TED API | [guide](https://brainsower.github.io/tutorials/eu-tenders-by-cpv-code/) |

The script works with **any** Apify Actor id, not only these.

## Cost and safety

- Runs are **billed to the Apify account that owns the token**. These Actors are paid per event (per result and per source checked); prices are on each Actor page.
- Use `--max-cost 0.10` to cap a run at $0.10 (`maxTotalChargeUsd` API parameter).
- The token is read from the `APIFY_TOKEN` environment variable and sent in the `Authorization` header, never in the URL. Do not commit it: `.env` files are git-ignored.
- Synchronous runs wait up to 300 seconds. For long jobs (big PDFs, many sites), start a run asynchronously and poll it; see the [Apify API docs](https://docs.apify.com/api/v2).

## License

MIT. Not affiliated with Apify.

[Create a free Apify account](https://console.apify.com/sign-up?fpr=2vk49s) to run it (affiliate link: BrainSower may receive a commission from Apify, at no extra cost to you).
