# Search visibility

The **Search visibility** GitHub Actions workflow checks pull requests without
submitting URLs. On pushes to main it compares the sitemap and HTML files with
the pre-push commit. It sends one IndexNow batch for new sitemap entries and
changed HTML pages still in the sitemap. CSS-only changes, removed URLs and
unlisted routes such as the unsubscribe form are excluded. For a moved page,
set up the redirect separately.

The workflow waits up to 12 minutes between initial and final checks for the
live key, robots.txt, sitemap and selected HTML to match the checkout. A
mismatch stops submission. The root text file named after the IndexNow key
is public ownership proof. Keep it in sync with the script. No account
credentials or visitor data are sent.

An HTTP 200 means the batch was received. A 202 means ownership validation
is pending. Neither guarantees indexing. Check the IndexNow report in Bing
Webmaster Tools. If publication was delayed, rerun the failed push job once
the same commit is live. If a newer deployment has superseded it, review the
affected pages in URL Inspection instead.

## Weekly review

Every Monday at 09:23 UTC the workflow checks the public files against main.
Use **Actions → Search visibility → Run workflow** on main to repeat the
read-only check. A green run confirms availability and matching content.
Index coverage and visits require the signed-in reports below.

Compare the same two complete seven-day periods in each report. Record the
date range and figures privately. Leave pending metrics blank. Never commit
raw query exports or account credentials.

| Report | Record | Follow up |
| --- | --- | --- |
| [Google Search Console](https://search.google.com/search-console?resource_id=sc-domain%3Aexplainme.co.uk) | Sitemap URLs discovered, indexed pages, impressions, clicks and leading queries | Inspect excluded pages and check the reason before requesting indexing. |
| [Bing Webmaster Tools](https://www.bing.com/webmasters/) | Sitemap status, URLs discovered, impressions and clicks | Inspect the homepage, FAQ and any tutorial missing from results. |
| Bing AI Performance | Total citations, average cited pages, leading pages and grounding queries | Compare the questions with the FAQ and tutorial text. This report covers Microsoft Copilots and partners only. |

After the first release, check that both sitemaps list the FAQ and inspect
`/faq/` separately. The site has no visitor analytics, so these reports do
not measure all AI referrals or App Store installs.

## Local checks

Preview the changes against the current main branch without network access.

```sh
python3 scripts/indexnow.py --before "$(git rev-parse origin/main)"
```

From a checkout matching production, verify public files without submitting.

```sh
python3 scripts/indexnow.py --check-live
```
