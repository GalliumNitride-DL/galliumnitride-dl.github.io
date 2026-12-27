"""Small explanatory figures for node entries without an exported renderer preview.

These are diagrams of worked examples. Keep them distinct from Unity's compiler
and interpreter snapshots so the online reference can reproduce both offline.
"""
from html import escape
from math import atan2, cos, fmod, pi, sin

WIDTH, HEIGHT = 432, 168
WHITE, PALE, FAINT, BG = "#e7f1fa", "#b5ccdc", "#40576b", "#111c27"
MINT, AMBER, PINK = "#6fe5ed", "#ffcb78", "#fa9ea5"


def text(x, y, value, color=PALE, size=14, anchor="middle"):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" font-size="{size}" '
            f'font-family="Segoe UI, Arial, sans-serif" fill="{color}">{escape(value)}</text>')


def line(x, y, u, v, color=FAINT, width=1.3, dash=False):
    style = ' stroke-dasharray="3 4"' if dash else ''
    return (f'<path d="M{x:g} {y:g}L{u:g} {v:g}" stroke="{color}" '
            f'stroke-width="{width}"{style}/>')


def arrow(x, y, u, v, color=MINT):
    a = atan2(v-y, u-x)
    return line(x, y, u, v, color, 2.6) + ''.join(
        line(u, v, u-9*cos(a+b), v-9*sin(a+b), color, 2.6) for b in (-.47, .47))


def rect(x, y, w, h, color, radius=4):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{radius}" fill="{color}"/>'


def dot(x, y, color, radius=4):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{radius}" fill="{color}"/>'


def diagram(caption, *parts):
    return caption, [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">',
        f'<title>{escape(caption)}</title>', rect(0, 0, WIDTH, HEIGHT, BG, 7), *parts, '</svg>',
    ]


def value_plot(caption, label, function, low=-1, high=1, ymin=-1, ymax=1, breaks=()):
    """Analytic example. Draw discontinuities separately rather than interpolating them."""
    def x(t):
        return 48 + (t-low)/(high-low)*360

    def y(s):
        return 125 - (s-ymin)/(ymax-ymin)*86

    parts = [text(216, 21, label, WHITE)]
    for t in sorted(set([low, (low+high)/2, high])):
        v = x(t)
        parts += [line(v, 34, v, 132, dash=True), text(v, 150, f"{t:g}")]
    for s in sorted(set([ymin, 0, ymax])):
        v = y(s)
        parts += [line(44, v, 411, v, dash=True), text(39, v+5, f"{s:g}", anchor="end")]
    points = []
    prev = None
    for i in range(361):
        t = low + i*(high-low)/360
        s = function(t)
        if s < ymin or s > ymax:
            prev = None
            continue
        jump = prev is None or any(prev < b <= t for b in breaks)
        points.append(f'{"M" if jump else "L"}{x(t):g},{y(s):.1f}')
        prev = t
    parts.append(f'<path d="{"".join(points)}" stroke="{MINT}" fill="none" stroke-width="2.4"/>')
    if low <= 0 <= high and ymin <= function(0) <= ymax:
        parts.append(dot(x(0), y(function(0)), AMBER, 3))
    return diagram(caption, *parts)


def numbers():
    yield "add", value_plot("Adding 0.25 shifts the entire ramp upward.",
                            "A + 0.25", lambda t: t+.25, 0, 1, 0, 1.25)
    yield "subtract", value_plot("Subtracting 0.5 centers the ramp. The right half stays positive.",
                                 "A − 0.5", lambda t: t-.5, 0, 1, -.5, .5)
    yield "multiply", value_plot("At a gain of two, a mask reaches one halfway across the ramp.",
                                 "A × 2", lambda t: t*2, 0, 1, 0, 2)
    yield "divide", value_plot("Dividing eye depth by 10 makes a distance of 10 units equal to one.",
                               "Eye depth ÷ 10", lambda t: t/10, 0, 20, 0, 2)
    yield "negate", value_plot("Negation reverses the sign on both sides of zero.",
                               "−A", lambda t: -t)
    yield "reciprocal", value_plot("The reciprocal changes sign across zero. At exactly zero DLFC returns zero.",
                                   "1 ÷ A", lambda t: 1/t if t else 0, -2, 2, -4, 4, [0])
    yield "remainder", value_plot("Remainder keeps the sign of A. Each complete unit starts a new ramp.",
                                  "Remainder of A ÷ 1", lambda t: fmod(t, 1), -2, 2, -1, 1, [-1.999, -.999, 1, 2])
    yield "minimum", value_plot("Values above 0.5 flatten at the ceiling. Lower values pass through.",
                                "Minimum of A and 0.5", lambda t: min(t, .5), 0, 1, 0, 1)
    yield "maximum", value_plot("Values below 0.5 rise to the floor. Higher values pass through.",
                                "Maximum of A and 0.5", lambda t: max(t, .5), 0, 1, 0, 1)
    yield "clamp", value_plot("The ramp stays between 0.2 and 0.8. Only the middle changes.",
                              "Clamp to 0.2 through 0.8", lambda t: max(.2, min(t, .8)), 0, 1, 0, 1)
    yield "compare", value_plot("In Greater or Equal mode, a value exactly at 0.5 produces one.",
                                "A ≥ 0.5", lambda t: int(t >= .5), 0, 1, 0, 1, [.5])
    yield "time", value_plot("A one-second sine cycle repeats twice as Level Time advances from 0 to 2 seconds.",
                             "Sine of Level Time × 2π", lambda t: sin(t*2*pi), 0, 2)


def lanes(caption, left, right, pairs, grouped=False):
    parts = [text(92, 24, left, WHITE), text(340, 24, right, WHITE)]
    center = 94
    for i, (a, b) in enumerate(pairs):
        y = center + (i-(len(pairs)-1)/2)*29
        color = (PINK, MINT, AMBER, WHITE)[i]
        parts.extend([rect(22, y-12, 140, 24, "#203244"), rect(270, y-12, 140, 24, "#203244"),
                      text(92, y+5, a, color), text(340, y+5, b, color),
                      arrow(172, y, 260, y, color)])
    if grouped:
        parts += [line(14, 42, 14, 146, AMBER, 2), line(14, 42, 19, 42, AMBER, 2),
                  line(14, 146, 19, 146, AMBER, 2)]
    return diagram(caption, *parts)


def mappings():
    yield "float", lanes("One Float connected to Base Color drives all three channels equally.",
                         "Float", "Base Color", [("0.45", f"{s} = 0.45") for s in "RGB"])
    yield "float2", lanes("This tiling value doubles horizontal repetition and leaves the vertical scale alone.",
                          "Vector2", "Tiling", [("X = 2", "U × 2"), ("Y = 1", "V × 1")])
    yield "float3", lanes("Only the Y component moves vertices. The position is measured in object space.",
                          "Vector3", "Vertex Offset", [("X = 0", "No change"), ("Y = 0.2", "Up by 0.2"), ("Z = 0", "No change")])
    yield "float4", lanes("A fourth component is an independent number. Route W to Alpha explicitly to use it as opacity.",
                          "Vector4", "After Split", [("X = 1", "Red"), ("Y = 0.5", "Green"), ("Z = 0", "Blue"), ("W = 0.7", "Alpha")], True)
    yield "property", lanes("Two materials can override one exposed Float independently. An untouched instance keeps the default.",
                            "Instance", "Glow", [("Graph default", "1"), ("Material A", "0.5"), ("Material B", "2")])
    yield "material", lanes("Scaling the incoming Base Color preserves the original tint at half strength.",
                            "Base Color", "Multiply by 0.5", [("R = 0.8", "0.4"), ("G = 0.5", "0.25"), ("B = 0.2", "0.1")])
    yield "normalUnpack", lanes("A flat tangent normal decodes to positive Z.",
                                "RGB", "Tangent normal", [("R = 0.5", "X = 0"), ("G = 0.5", "Y = 0"), ("B = 1", "Z = 1")])
    yield "normalBlend", lanes("A flat detail normal leaves a normalized base direction unchanged.",
                               "Inputs", "Blended normal", [("X  0.6 + 0", "X = 0.6"), ("Y  0 + 0", "Y = 0"), ("Z  0.8 × 1", "Z = 0.8")])
    yield "select", lanes("With True set to 8 and False set to 2, a negative condition also chooses 8.",
                          "Condition", "Result", [("−1", "8"), ("0", "2"), ("1", "8")])
    yield "split", lanes("Split a packed vector into individually addressable values.",
                         "One Vector4", "Four Floats", [("0.2", "X = 0.2"), ("0.4", "Y = 0.4"), ("0.6", "Z = 0.6"), ("0.8", "W = 0.8")], True)
    yield "combine", lanes("The RGB output takes X, Y and Z. W contributes only to XYZW.",
                           "Float inputs", "RGB", [("X = 0.2", "R = 0.2"), ("Y = 0.4", "G = 0.4"), ("Z = 0.6", "B = 0.6"), ("W = 0.8", "Unused")])
    yield "asColor", lanes("A numeric triple becomes an RGB value. All three numbers stay the same.",
                           "Vector3", "Color", [("X = 0.2", "R = 0.2"), ("Y = 0.4", "G = 0.4"), ("Z = 0.6", "B = 0.6")])
    yield "asVector", lanes("Each channel becomes a component available for vector operations.",
                            "Color", "Vector3", [("R = 0.2", "X = 0.2"), ("G = 0.4", "Y = 0.4"), ("B = 0.6", "Z = 0.6")])
    yield "output", lanes("Wiring One Minus into Smoothness overrides just that Lit channel. The others keep their original values.",
                          "Material", "Lit output", [("Metallic  0.8", "0.8"), ("Smoothness  0.3", "1 − 0.3 = 0.7"), ("Alpha  1", "1")])


def hex_rgb(rgb):
    return "#" + "".join(f"{round(max(0, min(1, c))*255):02x}" for c in rgb)


def swatches(caption, samples):
    parts = []
    for i, (label, rgb, note) in enumerate(samples):
        x = 84 + i*132
        parts += [text(x, 27, label, WHITE), rect(x-57, 42, 114, 79, hex_rgb(rgb)),
                  text(x, 145, note)]
    return diagram(caption, *parts)


def colors():
    yield "color", swatches("Raising green turns pure red into orange and then yellow.",
                            [("Red", (1, 0, 0), "1, 0, 0"), ("Orange", (1, .5, 0), "1, 0.5, 0"), ("Yellow", (1, 1, 0), "1, 1, 0")])
    yield "hdrColor", diagram("The red channel exceeds one. An ordinary swatch would hide the extra intensity.",
                              text(213, 25, "HDR emission", WHITE), line(222, 37, 222, 139, WHITE, dash=True),
                              text(222, 154, "1"), text(381, 154, "2"),
                              *[text(10, y+5, f"{s}  {v:g}", WHITE, anchor="start") +
                                rect(64, y-9, v*158, 18, color, 2)
                                for s, v, y, color in [("R", 2, 53, PINK), ("G", .5, 87, MINT), ("B", .1, 121, "#779fff")]])
    yield "lerp", swatches("Mixing the two endpoints at T = 0.5 gives equal red and blue values.",
                           [("T = 0", (1, 0, 0), "A"), ("T = 0.5", (.5, 0, .5), "Halfway"), ("T = 1", (0, 0, 1), "B")])
    weights = (.2126, .7152, .0722)
    yield "grayscale", swatches("For equally intense primary colors, green contributes the most to grayscale.",
                                [(label, (v,)*3, str(v)) for label, v in zip(["Red", "Green", "Blue"], weights)])
    rgb = (.9, .5, .2)
    gray = sum(x*y for x, y in zip(rgb, weights))
    for key, pivot, caption in (
            ("saturation", gray, "The same orange moves from its weighted gray to full color."),
            ("contrast", .5, "At zero contrast every channel is 0.5. Increasing contrast restores the channel differences.")):
        yield key, swatches(caption, [(f"Amount {a:g}", tuple(pivot+(c-pivot)*a for c in rgb), desc)
                                      for a, desc in [(0, "Gray"), (.5, "Half strength"), (1, "Original")]])
    yield "sampleInput", swatches("Inserting One Minus after Sample Input inverts the previous effect's color.",
                                  [("Earlier effect", (.2, .5, .9), "0.2, 0.5, 0.9"),
                                   ("Sample Input", (.2, .5, .9), "0.2, 0.5, 0.9"),
                                   ("One Minus", (.8, .5, .1), "0.8, 0.5, 0.1")])
    # Each primary vanishes on the edge opposite its vertex. The projection
    # direction is perpendicular to that edge, giving barycentric weights.
    r = 1 / ((1/272)**2 + (1/228)**2)
    channels = [
        ("r", "#f00", 80, 140, 80+r/272, 140-r/228),
        ("g", "#0f0", 216, 26, 216, 140),
        ("b", "#00f", 352, 140, 352-r/272, 140-r/228),
    ]
    yield "vertexColor", diagram("Interpolated vertex colors across a triangle. Each corner supplies one primary color.",
        "<defs>", *[
            f'<linearGradient id="{key}" gradientUnits="userSpaceOnUse" x1="{x}" y1="{y}" x2="{u:.2f}" y2="{v:.2f}">'
            f'<stop stop-color="{col}"/><stop offset="1" stop-color="#000"/></linearGradient>'
            for key, col, x, y, u, v in channels],
        '</defs><g style="isolation:isolate">',
        *[f'<path style="mix-blend-mode:screen" fill="url(#{k})" d="M80 140L216 26L352 140Z"/>' for k in "rgb"],
        '</g>', text(56, 145, "Red"), text(216, 19, "Green"), text(378, 145, "Blue"))


def shapes():
    yield "positionOS", diagram("Moving a mesh moves its pivot too. This vertex remains one local unit to the right.",
        *[rect(x-53, 47, 106, 78, "#253c51")+arrow(x, 86, x+53, 86)+dot(x, 86, AMBER)+
          text(x, 32, state, WHITE)+text(x, 147, "X = 1") for x, state in [(97, "Before"), (335, "After")]],
        arrow(175, 86, 258, 86, PALE))
    yield "normalOS", diagram("On a smooth arc, offsetting each vertex along its normal expands the outline.",
        '<path d="M98 140 A118 118 0 0 1 334 140" stroke="#b5ccdc" stroke-width="2" fill="none"/>',
        *[arrow(216 + 118*cos(a), 140 - 118*sin(a), 216+139*cos(a), 140-139*sin(a))
          for a in [pi*i/8 for i in range(9) if i != 4]],
        text(216, 103, "Original surface", WHITE))
    axes3 = [arrow(161, 103, 275, 118), arrow(161, 103, 96, 139, AMBER), arrow(161, 103, 161, 22, PINK)]
    for key, caption in (
        ("tangent", "Follow increasing U along the tangent. The surface normal points out of the plane."),
        ("bitangent", "The bitangent follows the second texture axis. Its direction can flip across mirrored UVs."),
        ("cross", "In this right-handed basis, the cross product of A and B points along the red normal.")):
        labels = ("A", "B", "A × B") if key == "cross" else ("Tangent", "Bitangent", "Normal")
        yield key, diagram(caption, '<path fill="#223749" d="M43 89L174 40L388 100L150 159Z"/>',
            *axes3, dot(161, 103, WHITE), text(313, 122, labels[0], MINT), text(69, 155, labels[1], AMBER),
            text(202, 27, labels[2], PINK))
    yield "transformDirection", diagram("After a 90° rotation around Z, local right points up in world space.",
        line(32, 104, 169, 104), line(78, 33, 78, 132), arrow(78, 104, 157, 104), text(110, 150, "Object   +X"),
        arrow(190, 79, 249, 79, WHITE), text(219, 62, "+90°"),
        line(265, 104, 397, 104), line(323, 19, 323, 130), arrow(323, 104, 323, 25), text(328, 150, "World   +Y"))
    yield "dot", diagram("For unit directions, the dot product falls from 1 to −1 as the angle opens.",
        *[arrow(x, 95, x+46, 95, AMBER) + arrow(x, 89, x+46*cos(a), 89-46*sin(a)) +
          text(x, 25, f"{a*180/pi:g}°", WHITE) + text(x, 138, out)
          for x, a, out in [(70, 0, "1"), (210, pi/2, "0"), (348, pi, "−1")]])
    yield "atan2", diagram("Positive angles run counterclockwise from +X. Directions just above and below −X meet at a seam.",
        line(105, 84, 327, 84), line(216, 25, 216, 143),
        arrow(216, 84, 120, 62, MINT), arrow(216, 84, 120, 106, AMBER),
        text(85, 57, "+2.92", MINT), text(85, 114, "−2.92", AMBER), text(344, 89, "0"),
        text(216, 19, "π/2"), text(216, 157, "−π/2"))
    for key in ("length", "distance", "normalize"):
        caption, start, end = {
            "length": ("The length of (3, 4) is 5.", "Origin", "(3, 4)"),
            "distance": ("The points differ by 3 horizontally and 4 vertically. Their distance is 5.", "A (1, 1)", "B (4, 5)"),
            "normalize": ("The gold arrow is (0.6, 0.8). Its length is 1 and its direction matches (3, 4).", "Origin", "(3, 4)")
        }[key]
        yield key, diagram(caption, line(171, 136, 249, 136), line(249, 136, 249, 32),
            arrow(171, 136, 249, 32), text(124, 140, start), text(280, 22, end),
            text(210, 155, "3"), text(268, 87, "4"), text(188, 81, "5", MINT),
            arrow(171, 136, 186.6, 115.2, AMBER) if key == "normalize" else "")
    yield "scenePosition", diagram("A visible surface sample and its depth identify a point on the camera ray in world space.",
       '<path fill="#1b3043" d="M56 87L360 16V151Z"/>', line(168, 44, 168, 135),
       line(302, 35, 302, 131, AMBER, 3), line(56, 87, 302, 57, MINT, 2.2),
       dot(56, 87, WHITE), dot(168, 73, WHITE), dot(302, 57, AMBER),
       text(55, 109, "Camera"), text(168, 154, "Pixel"), text(303, 24, "Surface", AMBER))


def pixels():
    yield "screenPosition", diagram("On a camera image, X increases to the right and Y increases upward. The center is (0.5, 0.5).",
        rect(97, 24, 238, 119, "#203244"), line(216, 24, 216, 143, dash=True), line(97, 83, 335, 83, dash=True),
        arrow(97, 143, 335, 143), arrow(97, 143, 97, 24), dot(216, 83, AMBER),
        text(216, 68, "(0.5, 0.5)", WHITE), text(67, 149, "(0, 0)"), text(365, 28, "(1, 1)"))
    for key, title, caption in [
        ("textureSize", "Texture", "A texture four pixels wide and two high has texel steps of 0.25 and 0.5."),
        ("screenTexelSize", "Screen", "One pixel right on this eight-column screen adds 0.125 to X and zero to Y."),
        ("inputSize", "Previous pass", "An image eight pixels wide and four high has an aspect ratio of two and a texel height of 0.25.")
    ]:
        w, h = (4, 2) if key == "textureSize" else (8, 4)
        s = 224 // w
        parts = [rect(18 + i*s, 30 + j*s, s-2, s-2,
                      MINT if (i, j) == (1, 1) else "#30475b", 1) for i in range(w) for j in range(h)]
        if key == "screenTexelSize":
            parts += [arrow(19 + 1.5*s, 29 + 1.5*s, 19 + 2.5*s, 29 + 1.5*s, AMBER)]
        yield key, diagram(caption, *parts, text(329, 47, title, WHITE),
                           text(329, 72, f"{w} × {h}"), text(329, 108, "Texel size", WHITE),
                           text(329, 131, f"(1/{w}, 1/{h})", MINT))
    yield "sampleTexture", diagram("Bilinear sampling halfway between all four texel centers gives the average of their values.",
        *[rect(44+i*64, 21+j*64, 62, 62, col, 1)
          for i, j, col in [(0,0,"#fff"), (1,0,"#000"), (0,1,"#000"), (1,1,"#fff")]],
        dot(107, 84, AMBER, 6), arrow(117, 84, 229, 84, AMBER), rect(249, 32, 122, 85, "#808080"),
        text(310, 141, "Value 0.5", WHITE))
    for key, caption, dx, dy in (
        ("ddx", "Across this pixel pair the input increases by 0.3. DDX measures the difference along screen X.", 1, 0),
        ("ddy", "For the marked pair the change is 0.1 along Y. Its sign depends on the input gradient and screen convention.", 0, 1)
    ):
        parts = []
        for i in range(2):
            for j in range(2):
                v = .2 + i*.3 + j*.1
                col = MINT if (i, j) == (dx, dy) or (i, j) == (0, 0) else "#385169"
                parts += [rect(53 + 68*i, 18 + 68*j, 63, 63, col),
                          text(84 + 68*i, 54 + 68*j, f"{v:.1f}", BG if col == MINT else WHITE)]
        direction = "X" if dx else "Y"
        yield key, diagram(caption, *parts, text(301, 46, f"Across {direction}", WHITE),
                           text(301, 86, "0.5 − 0.2" if dx else "0.3 − 0.2"),
                           text(301, 121, "0.3" if dx else "0.1", MINT, 18))


def figures():
    return {key: item for group in (numbers, mappings, colors, shapes, pixels) for key, item in group()}
