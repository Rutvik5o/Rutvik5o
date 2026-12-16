from pathlib import Path
import re

TARGETS = [
    Path("profile-3d-contrib/profile-night-rainbow.svg"),
    Path("profile-3d-contrib/profile-night-view.svg"),
]

NEW_FONT_CSS = (
    "* { font-family: 'Bahnschrift', 'DIN Alternate', 'SF Pro Display', "
    "'Segoe UI Variable Display', 'Avenir Next', system-ui, sans-serif; "
    "text-rendering: geometricPrecision; }\n"
    "text { letter-spacing: 0.9px; font-weight: 600; }\n"
)

HUD_OVERLAY = (
    '<rect x="2" y="2" width="1276" height="846" rx="20" fill="none" '
    'stroke="#00ffe7" stroke-opacity="0.24" stroke-width="1.8"/>'
    '<g fill="none" stroke="#00ffe7" stroke-width="2.2" stroke-opacity="0.72">'
    '<path d="M 18,44 L 18,18 L 44,18"/>'
    '<path d="M 1236,18 L 1262,18 L 1262,44"/>'
    '<path d="M 18,806 L 18,832 L 44,832"/>'
    '<path d="M 1236,832 L 1262,832 L 1262,806"/>'
    '</g></svg>'
)

for path in TARGETS:
    if not path.exists():
        continue
    s = path.read_text(encoding="utf-8")

    # Upgrade default Ubuntu/Arial font stack to geometric Cyberpunk display typography
    s = re.sub(r"\*\s*\{\s*font-family:[^}]+\}", NEW_FONT_CSS, s, count=1)

    # Match our exact Cyberpunk AI Lab dark palette (#050811 canvas, #00ffe7 cyan, #7c3aed radar)
    s = s.replace(".fill-bg { fill: #00000f; }", ".fill-bg { fill: #050811; }")
    s = s.replace(".stroke-bg { stroke: #00000f; }", ".stroke-bg { stroke: #050811; }")
    s = s.replace(".fill-fg { fill: #eeeeff; }", ".fill-fg { fill: #e2e8f0; }")
    s = s.replace(".stroke-fg { stroke: #eeeeff; }", ".stroke-fg { stroke: #e2e8f0; }")
    s = s.replace(".fill-strong { fill: rgb(255,200,55); }", ".fill-strong { fill: #00ffe7; }")
    s = s.replace(".fill-weak { fill: #aaaaaa; }", ".fill-weak { fill: #94a3b8; }")
    s = s.replace(".stroke-weak { stroke: #aaaaaa; }", ".stroke-weak { stroke: #64748b; }")
    s = s.replace("stroke: rgb(255,200,55);", "stroke: #00ffe7;")
    s = s.replace("fill: rgb(255,200,55);", "fill: #7c3aed;")

    # Round the background rectangle corners cleanly
    s = s.replace(
        '<rect x="0" y="0" width="1280" height="850" class="fill-bg"></rect>',
        '<rect x="1" y="1" width="1278" height="848" rx="20" class="fill-bg"></rect>',
        1,
    )

    # Add Cyberpunk HUD frame overlay once
    if 'stroke="#00ffe7" stroke-opacity="0.24"' not in s:
        s = s.replace("</svg>", HUD_OVERLAY, 1)

    path.write_text(s, encoding="utf-8")
    print(f"Styled {path} ({len(s):,} bytes)")
