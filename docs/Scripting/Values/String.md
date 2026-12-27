# String

String helpers count UTF-16 code units. A character outside the basic multilingual plane consumes two units.

| Expression | Result | Behavior |
| --- | --- | --- |
| `string.len(text)` | `int` | Count UTF-16 code units, up to 4,096. A supplementary character can occupy two units. |
| `string.lower(text)` | `string` | Invariant lowercase. Accepts up to 4,096 UTF-16 units. |
| `string.upper(text)` | `string` | Invariant uppercase. Accepts up to 4,096 UTF-16 units. |
