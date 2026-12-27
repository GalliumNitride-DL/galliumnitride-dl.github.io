# DLFC creator documentation

Write creator instructions in American English and Simplified Chinese. Use each locale's actual editor labels. Preserve identifiers, node keys, event names, asset names and tested example code. Keep parallel pages in docs/ and i18n/zh-Hans/docusaurus-plugin-content-docs/current/ with the same paths. Link the checked-in Markdown, never the staging tree. Use tables for comparisons and simple actions for tutorials.

The site owns the guides, static downloads, agent skill sources, shader notes and generators. The separate dlfcugc project owns game implementation, Unity fixtures, technical plans, sample sources, and level format migration records. See [the reference workflow](scripts/README.md). Rebuild shader node pages from the catalogs and node notes and refresh skill packages when their sources change.

Use `npm run check` to validate the site. For changes to APIs or sample releases, compare with `python scripts/check.py --game ../dlfcugc` when the sibling checkout is available. The website must build using its committed data alone. Check the locale switch, search, desktop and phone layouts in the production preview. Publish only on explicit request.

DLFC 0.5 is the schema 16 baseline. At a new game release, remind the owner to review one-way compatibility, verify both folder and bundled levels from the preceding version, confirm rejection of newer files and link the reviewed per-version format document from the game. Update version labels and samples together.
