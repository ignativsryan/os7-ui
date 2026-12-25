---
name: os7-ui
description: Design, implement and audit BlackBerry OS 7 and 7.1 smartphone interfaces and theme icons, including Bold, Curve and Torch trackpad, keyboard and touch layouts. Use for /os7-ui, BBOS 7 design or explicit adaptations of that era. Keep BlackBerry 10 Cascades, PlayBook and Android 7 conventions separate.
---

# BlackBerry OS 7 smartphone UI

Original guidance by BlackBerry (Research In Motion). This unofficial skill is an AI-assisted interpretation of [BlackBerry Smartphones UI Guidelines, version 7.1](https://developer.blackberry.com/devzone/files/design/bb7/UI_Guidelines_BlackBerry_Smartphones_7_1.pdf), published August 14, 2013, SWD-20130814110800966. Original publication © 2013 BlackBerry. All rights reserved. No affiliation or endorsement is implied.

## Choose a target

Identify the model, input methods, screen state and user task. When unspecified, use the **Bold 9900, 640 × 480, 287 ppi** as a stated working assumption. For ports, distinguish reference pixels from host layout units and respect the host's accessibility, key handling and system gestures.

Read [devices and icons](references/devices-icons.md) for dimensions, physical targets, icon materials and optical sizing. Read [interaction patterns](references/patterns.md) for menus, search, controls, dialogs, state and feedback. Consult the local copy at `references/blackberry-7.1.pdf` if available for exact examples. The linked official edition uses identical page numbers. Treat screenshots as examples and separate estimates from documented requirements.

## Design the primary flow

- Prioritize a short path to the frequent task. Use vertical content, important information first, thin separators and few nested layouts. Let the theme control text size and color. Keep controls legible at larger settings (pp. 9–11, 42, 53–56).
- **Home** uses a banner with time, date, network, battery, sound, notifications and search above the panel strip and app grid (pp. 63, 94). For scrollable panels, hint at neighbors on both sides. Prefer seven or fewer. Avoid continuous looping for two panels (pp. 64–66).
- **Application screens** use a compact title bar with only relevant status information. Add a brand icon sparingly at the root. Examine pp. 34, 64, 68 and 90 for the dark chrome, white or near-black content surfaces and blue focus gradients. Avoid importing a raised Cascades action circle.
- **Focus** is part of the design. Focus a primary enabled item, usually the first row. Restore focus and scroll position on return. Show a strong highlight, generally white on blue, preserving type metrics. Provide a non-color cue and accessible name for important states. A list can show a header and scroll arrows. Support N/P for next/previous where applicable (pp. 34–35, 53–54, 90–91).
- **Interaction** should work without guesswork. Trackpad movement moves focus. Click or tap on release executes the primary action. Holding opens an item pop-up where available. Without a primary action, click may open that pop-up. Keep trackpad alternatives for touch operations where supported. Menu opens full commands. Escape backs out one layer. End returns Home preserving state. Never make an irreversible operation a single-key shortcut (pp. 24–33).
- **Motion** communicates structure. Slide the next peer in from the right and the previous one from the left. Zoom in to drill down, out to return (p. 40).

## Review

For an audit, connect each concrete issue to a source page, its effect on use and a correction. For a build, inspect at native resolution and compare against the relevant example. Check focus, key-only traversal, touch reach, long strings, destructive confirmations and restoration on return. State which behaviors were exercised, simulated or left unverified. For icon work compare aligned silhouettes at actual size on light and dark backgrounds.

## Optical review

Apply these five checks to peer icons, controls and repeated UI elements. This is an additional review standard introduced in this skill. Historical platform specifications still apply.

1. **Visually aligned** — compare visible edges, baselines, spacing and internal details across each row and column.
2. **Visually proportional** — preserve natural shapes and balance visual weight, stroke thickness, detail and negative space against the group.
3. **Visually centered** — center each symbol within its container, then center the complete object in its slot. Account for asymmetric details and directional shapes.
4. **Visually the same height** — compare apparent tops and bottoms. Adjust rounded or pointed extremes when they look shorter than flat edges.
5. **Visually the same width** — compare apparent side edges and breathing room independently of height. Redraw narrow or wide forms as needed without stretching them.

Render the set side by side at actual target size, including its smallest export. Compare visible artwork before effects, then inspect the finished result in context. Use guides to catch offsets and remove them for a final visual check. Equal canvases and passing bounds checks alone cannot establish optical balance. Preserve hit areas and intentional hierarchy. Correct outliers and recheck their neighbors. Report any unverified size or deliberate exception.

Compare the solid object first, then check the final glow, shadow and highlights on light and dark backgrounds. Keep focus changes from shifting the object.
