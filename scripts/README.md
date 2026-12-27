# Creator reference workflow

Use Python 3.10 or newer from the root of this website. Website builds and normal checks use the committed data. No Unity installation, editor connection or adjacent game checkout is required.

```sh
python -m pip install -r scripts/requirements.txt
python scripts/check.py
```

The checks compare both language trees, shader node pages, plots, Lua signatures, documented limits, the Remap listing, Script Lab examples, MCP requests and the contents of the three skill ZIPs. Use `npm run check` to include site and rendered link checks.

## Edit documentation

| Change | Source and command |
|---|---|
| Guides, recipes, API copy | Edit both `docs/` and `i18n/zh-Hans/docusaurus-plugin-content-docs/current/`. Use the same file names and stable identifiers. |
| Node examples, formulas or related nodes | Edit [node-notes.psv](../data/node-notes.psv) using one pipe-delimited row per kind. Run `python scripts/graph_docs.py`. The files under both `ShaderGraph/Nodes` folders and the SVGs in `static/media/shader-graph` are generated. |
| Lua signatures and English API descriptions | After updating both guides, run the source review below to refresh [lua-api.json](../data/lua-api.json). |
| First Light tutorial | Edit [first_level.py](first_level.py) and the matching steps in the Get Started lessons. Run `python scripts/first_level.py` and recheck each bundle in DLFC. |
| Object, callback and helper detail pages | Edit templates and explanatory notes in [lua_pages.py](lua_pages.py). Run `python scripts/lua_pages.py --write` after updating the verified API data. |
| Agent guidance | Edit the [skill sources](../skills/README.md). Run `python scripts/check.py --pack` after any change to skills, API data or the Lua chapters in the ZIPs. The packages are written to `static/downloads/`. |

Do not manually edit the sample graphs' instruction text. A listing describes the exact wiring stored with it. Review diagrams and translations when a mode, formula or example changes.

## Refresh a release with a local game checkout

1. In the game project, choose **Tools → DLFC → Export Creator References**. Run the Unity reference, script setup, script runtime and Script Lab tests. For a changed sample, update the game bundle first and review its published copy and downloadable sources.
2. From the website root, substitute the actual game checkout path if needed.

```sh
python scripts/import_reference.py --game ../dlfcugc
python scripts/graph_docs.py
python scripts/check_lua.py --game ../dlfcugc --write
python scripts/check.py --game ../dlfcugc --pack
```

3. Review the generated diffs. Check both languages in the site preview. Inspect any new node illustrations and the effect of changes on older examples.

The importer reads only the public catalogs, compiled graph examples, plot values, graph localization keys and interpreter PNGs under the game's `Tools/ReferenceExport/`. Add `--check` to compare these exports without changing the site. The importer never copies a game checkout or changes the game files.

The optional `--game` verification also reads the app and schema versions, Lua registrations and limits, executable Lua and MCP fixtures, and matching sample bundles from that checkout. If guide code changes, reconcile the fixtures with the intended behavior in the game project and run its tests again. A successful schema check alone cannot prove runtime behavior.
