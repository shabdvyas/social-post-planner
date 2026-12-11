# Social Post Planner

![Python](https://img.shields.io/badge/python-3.8%2B-blue) ![License](https://img.shields.io/badge/license-MIT-green) ![Offline](https://img.shields.io/badge/offline-no%20API%20keys-brightgreen)

Plan a week of social media posts from your terminal — no account, no scheduler subscription, just a local JSON file.

## Features

- Add posts with date, platform, caption and status (`idea` / `draft` / `scheduled` / `posted`)
- List and filter by platform or status
- 7-day week view so gaps and rest days are obvious
- Export the whole plan as a Markdown checklist

## How to Run

```bash
python3 social_post_planner.py add --date 2026-12-10 --platform instagram --caption "New AI reel!" --status draft
python3 social_post_planner.py list
python3 social_post_planner.py week --from 2026-12-07
python3 social_post_planner.py export --out plan.md
```

## Example output

```
ID   DATE         PLATFORM    STATUS      CAPTION
1    2026-12-10   instagram   draft       New AI reel!

Total: 1 post(s)
```

## Author

**Shabd Vyas** — Junior AI Engineer
