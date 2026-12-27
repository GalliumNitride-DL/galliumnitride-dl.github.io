# Basic helpers

Lua supports local functions, tables, control flow and arithmetic. The environment omits `pairs`, `print`, `require` and `table.insert`. Use `ctx.log` for diagnostics.

| Expression | Result | Behavior |
| --- | --- | --- |
| `assert(value, message?)` | `value` | Returns the first argument if truthy. Otherwise raises a callback error. Optional message up to 512 UTF-16 units. |
| `error(message)` | `never` | Raises an error with a string up to 512 UTF-16 units. |
| `ipairs(list)` | `iterator` | Iterate consecutive integer slots from 1 until the first `nil`. Use `for i, v in ipairs(list) do … end`. For named fields use direct access. |
| `type(value)` | `string` | Lowercase runtime type, for example `"number"`, `"table"`, `"function"` or `"nil"`. A vector is a table. |
| `tonumber(value)` | `number?` | Accepts a number or a numeric string up to 128 UTF-16 units. Use a period for decimals. An invalid numeric string returns `nil`. Other argument types raise an error. |
| `tostring(value)` | `string` | Formats a finite number, bounded string, Boolean or `nil`. For a handle pass `obj.name` or `obj.id`. |

`?` indicates an optional argument or nullable result.
