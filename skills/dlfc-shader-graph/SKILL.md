---
name: dlfc-shader-graph
description: Design, explain, diagnose and edit DLFC UGC Lit material and Screen Filter shader graphs, typed overrides, and graph performance. Use for DLFC runtime graph_catalog, graph_validate and graph_edit workflows. Unity Shader Graph assets and handwritten shader source use different formats.
---

# DLFC Shader Graph

Identify the required output, current material mode or effect stack, and scope of reuse. DLFC consumes typed graph source. Use HLSL and instruction listings only to illustrate behavior.

## Plan from current data

- For live work use DLFC's runtime MCP. Call `editor_state` to identify the open level. If missing, direct the user to **Preferences → MCP → Start Server → Copy Client Configuration**. Without a connection, provide a proposed graph and wiring steps. Label it as unverified.
- Page `graph_catalog` without an ID for definitions, ports, templates and limits (`offset`, `limit` up to 200). With a graph ID read `source`, material users, diagnostics, instructions and costs. For offline lookup in a release ZIP, query `references/graph-catalog.json` by `nodes[].kind` and `references/graph-examples.json` by that key. Each example has a complete `source` and the compiler's `program` text for that wiring. For shader-style formulas, edge cases, troubleshooting advice and related nodes, look up the same key in the pipe-separated `references/node-notes.psv`. The formulas are explanatory pseudocode. Use the program listing for actual instructions and identify the wiring that produced them. Load only the relevant entry. Live definitions take precedence.
- Inspect `asset_info` for the material, graph and affected users. For filters read `environment` with document and revision, including the effect stack. If a client hides this mixed read/write tool, indicate that filter uses remain unverified. Do not infer filter use from the material user list. Preserve other users of shared graphs unless a shared change was requested. A per-material exposed override may suffice. Recheck `editor_state` around these reads and discard results spanning different revisions or documents.
- Read [wiring rules and examples](references/graphs.md) before building a payload. Keep existing stable IDs, property types, connections, layout and animation targets outside the requested change.

## Validate before editing

1. Use `graph_validate` with the intended full source and/or material bindings. For a new graph choose an unused name and ID and set `create: true`. For an existing graph omit `create`. Never send compiled words. A dry-run request ends after validation.
2. Verify protocol success, `isError` false or absent and `structuredContent.valid` true. Otherwise use `code`, `message` and `diagnostic` to identify the offending node or port. Resolve failures before writing.
3. For authorized edits send the validated arguments with `document` and `revision` to `graph_edit`. A stale base requires fresh reads and validation. On timeout, read back before retrying. Stop if the level changed. Leave saving and switching levels to the user.
4. Read back `source` and bindings, check affected users and compare `level_checks`. Report the applicable program costs and warnings. If requested, verify visually with the appropriate `screenshot` source. Distinguish compilation from an observed rendering result.
