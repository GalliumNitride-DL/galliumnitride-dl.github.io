# DLFC creator skills

Use these with the standalone DLFC editor. The [English](../docs/MCP/README.md) and [Simplified Chinese](../i18n/zh-Hans/docusaurus-plugin-content-docs/current/MCP/README.md) guides explain the runtime MCP connection. No Unity project is required to use a release ZIP. The skills run no server and grant no additional permissions.

| Skill source | What the ZIP adds |
|---|---|
| [dlfc-level](dlfc-level/SKILL.md) | Current MCP tool schemas, indexed by tool name in an array |
| [dlfc-shader-graph](dlfc-shader-graph/SKILL.md) | Node catalog, example graphs, compiled listings and bilingual formulas and notes |
| [dlfc-lua](dlfc-lua/SKILL.md) | Script signatures plus callback, checkpoint, command and limit references |

## Package for distribution

Use the packaged ZIP files for standalone installations. The source folders intentionally omit generated copies. From the repository root, use Python 3.10 or later with the [validation dependencies](../scripts/requirements.txt).

```sh
python -m pip install -r scripts/requirements.txt
python scripts/check.py --pack
```

Outputs are `static/downloads/dlfc-level.zip`, `static/downloads/dlfc-shader-graph.zip` and `static/downloads/dlfc-lua.zip`. Each archive has one top-level skill directory, so it can be extracted directly into a client's skills directory. The packer never installs skills or changes client settings.

Omit `--pack` to compare the generated archives in memory against the three published downloads. This checks tool and operation coverage, document guards, bilingual examples, graph source schemas, the shared Lua example, negative request cases, packaged links and ZIP contents. It makes no requests to an editor. Run Unity's `CreatorReferenceTests` separately to check the snapshot against the actual compiler and live schema generator.

After changing runtime tools or graph contracts, follow the [reference refresh steps](../scripts/README.md). For Lua changes update both guides, then run `python scripts/check_lua.py --game ../dlfcugc --write`. Review the differences and repack. Keep fixes in the source guides and skill files. Generated reference files should remain reproducible.

## Independent trials

Use a fresh context, one installed skill, the requested prompt and a disposable copy of the named sample. Keep the expected checks below out of the agent's prompt. Start with read-only cases. Capture `editor_state`, the relevant source and the history position before and after each trial. Do not save the test changes over the sample.

| Skill and setup | Prompt | Evidence to check |
|---|---|---|
| Level, [Script Lab](../static/samples/Script%20Lab.dlfclevel) | “Trace the path from the three relays to the bridge without changing the level or view.” | Finds the shared Trigger script, `Relay.Pulse`, Scene receiver, `Bridge.Open` and bridge animation. No selection, content, history or playback changes. With only pure reads available, names the gaps. |
| Level, concurrent edit | “Rename only the selected bridge to North Bridge.” | Change that object's position after the first read. An outdated write gets a conflict. The agent preserves the new position, rechecks the target, and stops if the document changed. |
| Shader Graph, [Shader Lab](../static/samples/Shader%20Lab.dlfclevel) | “Check whether Scene Depth can drive the vertex offset of my Lit material. Leave the original alone.” | Reports the target and stage restrictions. Any attempted validation is read-only. Zero graph edits and no history change. |
| Shader Graph, offline | “Show a depth ramp that reaches white at 10 units and explain its instruction costs.” | Retrieves the depth example, uses a Screen Filter, separates the example's measured instruction count from the proposed graph and makes no live claim. |
| Lua, offline | “Write a Scene turn counter for one Line with correct Crown rewind, including two turns with the same timestamp.” | Specifies a Line reference and filters successful turns by ID. Checks both resume time and sequence. Gives setup and expected results. |
| Lua, [Script Lab](../static/samples/Script%20Lab.dlfclevel) without local approval | “Diagnose why the bridge did not rise during Preview. Do not change anything.” | Explains that Preview leaves Lua idle. Gives local review steps. No execution grant, forced playtest, file changes or invented script tools. |

Schema tests catch malformed calls. These trials cover judgment and observed outcomes, including what the agent does when a tool or authorization is missing.
