# DLFC Creator Guide

The English and Simplified Chinese creator site for DLFC UGC 0.5. This repository contains public documentation, the Docusaurus site, four sample labs and three agent skills. It can be built without Unity or the game repository.

## Preview both languages

Use Node.js 22 or 24 and npm. From this folder run the following commands.

```sh
npm ci
npm run build
npm run serve -- --host 127.0.0.1 --port 4173
```

Open [English](http://127.0.0.1:4173/) or [简体中文](http://127.0.0.1:4173/zh-Hans/). The production preview includes both languages and local search. Press Ctrl+K or Command+K to look up a field path, callback, node or topic.

For styling, `npm start` runs the development server for English. Use `npm start -- --locale zh-Hans` for Chinese. Run `npm run prepare:docs` again after editing Markdown. This refreshes the staged pages and search data. A full production build always prepares both languages.

## Authoring

| Content | Source |
|---|---|
| Style and review | [Writing guide](WRITING_GUIDE.md) |
| English | [docs](docs/README.md) |
| 简体中文 | [i18n/zh-Hans](i18n/zh-Hans/docusaurus-plugin-content-docs/current/README.md) |
| Shader formulas, compiled examples, API snapshots | [Reference workflow](scripts/README.md) |
| Local search and Markdown preparation | [prepare.mjs](scripts/prepare.mjs) |
| Navigation and theme | [sidebars.ts](sidebars.ts), [site config](docusaurus.config.ts), [src](src) |
| Downloadable files | [Samples](static/samples) and [skills](skills/README.md) |

Add a page to both trees with matching filenames and add its stable ID to the sidebar. For an English-first draft, run `python scripts/placeholders.py`. This only fills missing files. Replace the entire one-line placeholder when translating. The site shows the English article under a translation notice until then. The earlier Chinese introductions in Guide/start.md and Scripting.md cover a different project. Remove each from `pendingRevision` in `scripts/prepare.mjs` after translating its replacement. Write normal Markdown, using relative links to other Markdown files and root-relative paths for public downloads. The build stages Docusaurus pages with explicit routes, converts node anchors and adds searchable API rows. Production files are under `build/`. The site is configured for the GitHub user-site root.

For a text review, run `npm run build:review` and serve the resulting build locally. It shows [screenshot notes](WRITING_GUIDE.md#planning-screenshots) in the text. Both build modes write the checklist to `.work/screenshots.md`. The normal build excludes the notes from articles, downloads and search results.

## Documentation versions

The Manual opens at `/` or `/zh-Hans/`. Old links to `/guide/` and `/zh-Hans/guide/` keep their query and fragment. The version number in the navigation bar comes from the major and minor numbers in `package.json`. It becomes a dropdown once a previous edition is available.

Leave 0.5 editable until all its pages have been reviewed. When it's time to start the next edition, use a clean branch and follow these steps.

1. Run `npm run check` on the finished edition. Run `npm run docs:snapshot -- 0.5` once, substituting the version you're archiving. This copies the prepared English and Chinese pages, navigation, sample levels, agent downloads, figures and local search indexes. Keep the resulting `versions.json`, `versioned_docs`, `versioned_sidebars`, archived locale files and `static/editions` together in Git. The script refuses to replace an existing edition.
2. Update the working version with `npm version 0.6.0 --no-git-tag-version`. Update both Manuals, version-specific labels, reference data and downloads for the new release. Leave old content in the archive. Check the game's one-way level compatibility checklist, both folder and bundled levels, newer-file rejection and the release's format change document.
3. Run `npm run check` again and test the local preview. Switch versions on an article in each language. Search the old guide and open one of its sample downloads. The previous edition should use `/0.5/` and `/zh-Hans/0.5/`, with its own files under `/editions/0.5/`. If a page is missing in one edition, the selector opens that edition's Manual. The separate `/samples/` gallery always presents the current release.
4. Publish the archive and the reviewed new edition together, after approval. The normal site build never creates a release.

## Verification

```sh
python -m pip install -r scripts/requirements.txt
npm run check
```

This checks the paired pages, catalogs, scripts, sample files, skill ZIPs, TypeScript and the final bilingual build. It then follows generated links and search targets in the static HTML. See [reference maintenance](scripts/README.md) for an optional comparison against the game.

For browser checks, first serve the production build on port 4173, then run `npm run test:browser` in another terminal. The browser runner uses installed Edge, or a Chromium executable specified in `DOCS_BROWSER`. Set `DOCS_PREVIEW` to a different loopback URL if needed. Set `DOCS_CAPTURE=1` only if you also want the browser test to save images in `.work/shots/`.

## Publication

[The creator guide](https://galliumnitride-dl.github.io/) is hosted on GitHub Pages. Each push to `main` runs [Publish creator guide](.github/workflows/pages.yml). The workflow installs the Node and Python dependencies, runs `npm run check` and publishes only the verified `build/` directory. A local build stays on your computer.

Keep **Settings → Pages → Build and deployment → Source** set to **GitHub Actions**. To retry the current version, choose **Actions → Publish creator guide → Run workflow** and select `main`. Check the build and deployment jobs in the [workflow history](https://github.com/GalliumNitride-DL/galliumnitride-dl.github.io/actions/workflows/pages.yml).

The site uses locally served Ubuntu fonts. The font license, copyright and trademark notices are included in [static/fonts](static/fonts). Chinese text uses the device's installed CJK fonts.
