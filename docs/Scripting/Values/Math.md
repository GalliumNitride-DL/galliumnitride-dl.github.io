# Math

Angles use radians unless a function explicitly converts between degrees and radians. Each attachment has its own random sequence. Drawing and simulation share that sequence.

| Expression | Result | Behavior |
| --- | --- | --- |
| `math.pi` | `number` | π. One full turn is `2 * math.pi` radians. |
| `math.sin(x)` | `number` | Sine of radians. |
| `math.cos(x)` | `number` | Cosine of radians. |
| `math.tan(x)` | `number` | Tangent of radians. Avoid odd multiples of π/2. |
| `math.rad(degrees)` | `number` | Degrees to radians. |
| `math.deg(radians)` | `number` | Radians to degrees. |
| `math.abs(x)` | `number` | Absolute value. |
| `math.sqrt(x)` | `number` | Square root. Keep x nonnegative to avoid a nonfinite result. |
| `math.floor(x)` | `number` | Round toward negative infinity. |
| `math.ceil(x)` | `number` | Round toward positive infinity. |
| `math.min(a, b)` | `number` | Smaller of two numbers. |
| `math.max(a, b)` | `number` | Larger of two numbers. |
| `math.clamp(x, low, high)` | `number` | Restrict x to an inclusive interval. Keep low ≤ high. |
| `math.lerp(a, b, t)` | `number` | Linear interpolation from a to b. Clamps t to 0–1. |
| `math.smoothstep(a, b, t)` | `number` | Ease from a to b using a cubic curve with zero end slopes. Clamps t to 0–1. |
| `math.random()` | `number` | Next value from this instance's own stream, 0 inclusive to 1 exclusive. No range or seed argument. Retry continues the sequence. Restart creates new streams in attachment order. |

Arguments for vector, color, rotation and interpolation helpers must be finite. Components must lie within ±1,000,000.
