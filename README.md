# ExplainMe Web

A lightweight, mobile-first website for ExplainMe Family, an iPhone app for everyday reflection and family communication.

Public routes: `/`, `/guides/`, `/faq/`, `/watch/`, `/tutorials/`, `/support/`, `/privacy/`, `/terms/`. Static HTML/CSS with local assets and native disclosures. No analytics. A local homepage script closes the mobile menu on section jumps. Only /unsubscribe/ uses a token script and an explicit POST form. Deploy the API first. Review the revised privacy wording before publication.

## Shared navigation

Edit the header and footer in `scripts/navigation.py`, then run `python3 scripts/navigation.py` to refresh existing pages. The tutorial and parent guide generators use the same header and footer.

## Parent guides

Edit the guide copy in `scripts/parent_guides.py`. Run `python3 scripts/build-parent-guides.py` from the repository root to rebuild the library, articles and sitemap entries. The generator shares the FAQ footer. Commit the generated pages with the source changes.

## Stylesheet versions

After editing CSS or adding a stylesheet link, run `python3 scripts/version_stylesheets.py` and commit the updated pages with the CSS. Each local stylesheet URL uses the first 12 hex characters of its SHA-256 digest. The tutorial generator uses the same helper. The pull request check flags stale versions.

## Preview and validation

```sh
python3 -m http.server 4173 --bind 127.0.0.1
python3 -m unittest discover -s tests -v
```

Open `http://127.0.0.1:4173/`. Test phone and desktop widths. Optional QR regeneration: install `requirements-dev.txt`, then run `python3 scripts/generate-qr.py`; serving the site needs no third-party packages.

See [the design, asset provenance and verification brief](docs/website-refresh.md). The redesign is a review candidate. Existing public privacy and terms main content is unchanged and needs its separate review; do not infer legal approval from this PR.

## Publication boundaries

GitHub Pages uses `main` / repository root with `CNAME` set to `explainme.co.uk`. Merging a website change can publish it. Review the final candidate before merging. No custom-domain or hosting changes are required.

Unpublished policy review material under `_review/` is excluded from Pages by `_config.yml`, alongside development scripts/tests/docs. Do not remove that exclusion or add `.nojekyll`. Exclusion controls website publication; repository content may still be public. Privacy draft PR2 is separate from this redesign; publish approved legal wording through a separately authorised change.

## App Store links

- App: https://apps.apple.com/app/id6760954081
- Privacy: https://explainme.co.uk/privacy/
- Terms: https://explainme.co.uk/terms/
- Apple standard EULA: https://www.apple.com/legal/internet-services/itunes/dev/stdeula/

The badge and static QR link directly to the same app, without a tracking redirect. Plan/pricing details are shown in the app. Support: `support@explainme.co.uk`.

## Search visibility

See [IndexNow notifications and weekly search checks](docs/search-visibility.md).
