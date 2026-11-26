# Shopify Monthly Reviews

Automation that scrapes Shopify App Store reviews and uploads them as a CSV to
a Google Drive folder, where a reporting dashboard picks them up.

## Why

The monthly review report started with someone scraping reviews by hand and uploading a
file before the dashboard could be refreshed. This removes that step: one click in GitHub Actions
scrapes the reviews and puts the file in Drive.

## How it works

```
GitHub Actions ("Run workflow" button; a daily schedule can be switched back on)
   -> shopify_reviews_2.py   scrape reviews for the listed developer pages / apps
                             -> timestamped CSV
   -> upload step            Google Drive API (PyDrive2) with a service account
                             -> updates the file if it exists, otherwise creates it
   -> dashboard              reads the CSV from the Drive folder
```

- **Scraper** (`shopify_reviews_2.py`): requests + BeautifulSoup. For a developer page it
  finds every app; for each app it pages through reviews newest-first and stops at the
  date boundary.
- **Workflow** (`.github/workflows/main.yml`): runs the scraper, finds the CSV it produced,
  and uploads it with `upload_to_drive.py`.
- **Credentials**: the service-account key lives only in the repository secret
  `GDRIVE_SERVICE_ACCOUNT_KEY`. Nothing secret is stored in the code.

## Run it locally

```bash
pip install -r requirements.txt
python shopify_reviews_2.py   # writes the CSV to the current folder
```

The interactive version, with a URL box and date picker, is
[Shopify-Reviews-Scraper](https://github.com/TrippyHubb/Shopify-Reviews-Scraper).
