# Writing the DLFC Creator Guide

Write for someone who knows Dancing Line and wants to make a level of their own. They may have never used a 3D editor. Familiarity with the game tells them what a Crown does. It doesn't tell them what a Crown's **Line Data** field stores.

Use [Get Started](docs/Guide/Beginner/README.md) to hear the guide's voice. Use the current editor and verified behavior to decide what it says.

## Decide what the reader came to do

| Section | Reader’s question | Shape of the answer |
|---|---|---|
| Get Started | How do we make a level? | Build one level together. Explain each new concept as it becomes useful. |
| Advanced Topics | What does this field do, and why can’t I see it here? | Name the selection, window and section. Explain fields in the order they appear. Put conditions and exceptions beside the affected field. |
| Sample Levels | What makes this particular effect work? | Point to the actual object, property and connection in the sample. Say what changes if the reader adjusts it. |
| Shader and scripting references | What can I connect or call here? | Give exact names, accepted inputs, output or side effect, availability, timing and limits. Separate ordinary usage from implementation details. |
| MCP | What can an agent do to my level? | Name the prerequisite, operation, scope, visible result and any user decision. Keep the tool reference precise. |

## Voice

- Write in American English. Address the reader as **you**. Use **we** when we really are doing something together or explaining a choice. A field description can usually start with the field's effect.
- Be conversational. “Now for our player, which is the Line” is a natural transition in a lesson. “Albedo (the material's base color)” gives a reader the vocabulary to find the control again. A brief aside is welcome if it sounds natural. Never require a joke or a question in every section.
- Introduce the actual thing before its technical term. Explain who owns it and what it affects. A material can be shared by many objects. That is why editing it can change every wall in the level.
- Let readers make creative decisions. Distinguish “must” for a requirement, “usually” for advice with a reason, and “for example” for one possible value. Never turn a screenshot's coordinates, name or color into a requirement.
- Preserve a little useful repetition. Someone arriving through search may never have read the previous page. Name the object and window again when it prevents ambiguity.
- Give readers the right amount of detail. Explain why **Preview** can take control of a transform. Assume they know how to click a tab. Introduce a picker once and link to its controls when the details matter.
- Prefer a direct statement to a slogan, a contrast or a string of commands. Use short paragraphs and complete sentences. Reserve numbered lists for operations whose order matters.

In [The Ending Pyramid](docs/Guide/Beginner/Pyramid.md), we already have a level, but there's no way to finish it. That's enough reason to introduce a Trigger. Keep the reader's own level in view and allow them to make their own choices. A sentence such as “Give it a name” is fine when the choice really is theirs. If a name needs to match a broadcast, say so.

A reference page can have the same voice. [Selection and History](docs/Guide/selection.md) starts by asking what **Ctrl+C** copies when you've clicked a Mesh's Position. Give the answer right away. Readers looking up a control shouldn't have to perform an exercise to find out how it works.

## Writing a field reference

Start with what the object or system controls and where to find it. Use the editor's section titles as headings. A reader should be able to scan down the page in the same order as the Inspector.

For each field, answer the relevant questions below.

1. What is its exact label? Which selection, toggle, type or mode reveals or disables it?
2. What changes when you edit it? Which object, instance, shared asset or camera is affected?
3. What are the choices? For numbers, what are the units, coordinate space, time origin or comparison basis? Include meaningful limits and defaults when verified. Explain zero, an empty reference or an inherited value when it has a special meaning.
4. Does it affect the editor, Preview, Playtest or the saved level? Does another setting override it? Explain different behavior after a respawn only where it matters.
5. Can it be animated, recorded, reset or edited on multiple targets? Refer to the relevant matrix or shared control page instead of duplicating a catalog.

Use two-column tables for related settings. Split long tables by module. Put a mode-specific table immediately after its mode selector. Put context menu commands, shortcuts and touch gestures near the control they affect. Don't list internal storage, derived fields or unimplemented features as controls.

For example, a description of **Use Delta** can read as follows.

> With **Use Delta** on, Position adds an offset to the position supplied by earlier nodes and tracks. If that position is moving, the offset moves with it. With it off, Position is the destination in the parent’s coordinate space. A Y value of 2 can therefore mean “move up two units” or “end at Y = 2.”

That example explains a distinction. A series of steps for building an elevator belongs in a lesson. If the field description is already clear, leave the example out.

## Labels, links and illustrations

- Use **bold** for UI labels and **File → Save as Bundle** for a menu path. Use code formatting for identifiers, property paths, values to type and literal strings. Preserve spelling, punctuation and case in the application, source examples and APIs.
- Link the first useful mention of a related concept to its checked-in Markdown page or exact section. Use descriptive link text. Keep the answer on the current page if readers need it to understand the field. Avoid a link on every repeated label.
- Use a quotation for a short aside, alternative or exception. Keep prerequisites and consequences of destructive actions in the main text.
- Write and review the text first. Add a real screenshot when it helps locate a control or interpret the result. Place it beside the relevant description. Use a close crop for a small module, the full window for navigation. Give the image meaningful alt text and a caption explaining what to notice. A picture must never be the only record of a required value.
- Check each example against its screenshot, especially time, units, axis signs, checkboxes and identifiers. Check the result at the stated speed. Keep examples self-contained and make clear which settings the reader can change.

## Planning screenshots

Put each note on its own between paragraphs, immediately after the text it illustrates. Use a short, unique ID in each language. The subject names the feature. Describe what to select and what the reader should notice. Add annotations only when a label or arrow would help.

```md
<!-- Screenshot
ID: example-material-users
Subject: Objects using the same material
Show: Select a material shared by two walls and show both references in the results.
Annotations: Mark the material name and the two object names.
-->
```

Run `npm run build:review` to see the notes in context. The checklist at `.work/screenshots.md` lists each source file and ID. The public build leaves the notes out. When a figure is ready, replace the whole comment with the image and caption. Keep any instructions a reader needs in the text.

## Review before publishing

1. Compare the English page with the visible controls, localized labels and actual behavior. Check alternative modes, empty selections, disabled controls and supported platforms. Use the local editor and runtime source when reviewing offline. Mark untested behavior for review outside the published prose.
2. Read the page once as a newcomer and once starting at a single field. Remove repeated setup, unexplained terms and unnecessary examples. Verify exact link destinations and incoming anchors after moving a heading.
3. Follow the [reference workflow](scripts/README.md) for generated pages and validated examples. Update the matching language files when translating. Keep an approved earlier translation intact while the new English copy is under review.
4. Run `npm run check` and the local browser tests described in [README](README.md). Check the table widths, links, search, locale switch and mobile layout. Review images in a separate pass when the text is settled.
