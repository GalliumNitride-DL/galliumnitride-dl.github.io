# Script properties

Declare each field in the Script sidebar. Lua reads the current attachment’s value through `ctx.props` using the case-sensitive key. The label can change independently. Use **Copy Accessor** to get the exact expression.

Keys use ASCII letters, digits and underscores. The first character cannot be a digit. Lua keywords are reserved. Unknown keys raise an error.

## Values and access

| Property type ID | Lua type | Behavior |
| --- | --- | --- |
| `Number` | `number RW` | Finite number. |
| `Integer` | `int RW` | Whole number from −2,147,483,648 to 2,147,483,647. |
| `Boolean` | `bool RW` | Use `true` or `false`. Numbers are rejected. |
| `Text` | `string RW` | Up to 4,096 UTF-16 units. A required field needs nonblank text at startup. |
| `Vector3` | `Vector3 RW` | Three numeric components. Read a copy and assign it back. |
| `Color` | `Color RW` | Authored RGB, initially opaque. Use 0–1 channels for normal color. |
| `HDRColor` | `Color RW` | Authored RGB, initially opaque. Supports bright values above 1. The destination may clamp them. |
| `Object` | `Object? R` | Any existing object. Empty optional references give `nil`. |
| `Line` | `Line? R` | A Line handle. Empty optional references give `nil`. |
| `Broadcast` | `string R` | Broadcast Output. Declare the channel on this attachment before sending. |
| `BroadcastInput` | `string R` | Broadcast Input. Subscribes this instance to matching `OnBroadcast` events. |

`R` means read-only wiring. `RW` means writable during a permitted callback. Use `nil` checks for optional handles. The editor displays `Broadcast` as **Broadcast Output** and `BroadcastInput` as **Broadcast Input**.

## Lifetime

An explicit attachment override wins over the asset default. A successful callback changes the instance’s runtime value. This survives respawn. Restart builds a fresh copy using the authored values.

Required references must be assigned. A nonempty reference must resolve even when optional. Channels are case-sensitive and limited to 256 UTF-16 units. Blank channels make no connection. Renaming a channel updates declared fields. Review any hard-coded names separately.
