# BlackBerry OS 7 UI

**All credit for the original UI and UX guidance belongs to BlackBerry (Research In Motion).** The repository owner converted the material into a skill with AI assistance and claims no authorship of the original guidelines.

Use [os7-ui](SKILL.md) to design or review a classic BlackBerry smartphone screen, plan keyboard and trackpad interactions, or check a set of launcher icons. Specify a device such as the Bold 9900, Curve 9320 or Torch 9860. The skill uses the Bold 9900 as its default reference.

- [Devices and icons](references/devices-icons.md) covers screen sizes, input methods, touch targets, materials and icon proportions.
- [Interaction patterns](references/patterns.md) covers full menus, pop-ups, controls, search, dialogs and progress feedback.
- [Icon checker](scripts/check_icons.py) measures the visible object on a transparent PNG before the glow and shadow are added.

## Install in Codex

For a new installation, run these commands in a terminal.

```sh
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
git clone https://github.com/ignativsryan/os7-ui.git "${CODEX_HOME:-$HOME/.codex}/skills/os7-ui"
```

Start a new session, attach a screenshot and try this prompt.

> Use $os7-ui to review this inbox for the Bold 9900. Check how I can select a message, open its menu, cancel deletion and return to the same row. Cite the relevant pages and flag anything a screenshot cannot establish.

## Optional icon check

The checker requires Python 3 and Pillow. From the skill folder, run the following command with your transparent object layers.

```sh
python3 scripts/check_icons.py --size 92 path/to/solid/*.png
```

Use 46, 68 or 92 according to the target device. The CSV output includes dimensions, percentage of the canvas occupied along the larger axis and offsets from the center. Inspect visual weight, lighting and recognizability separately.

## Source and disclaimer

BlackBerry, [BlackBerry Smartphones UI Guidelines, version 7.1](https://developer.blackberry.com/devzone/files/design/bb7/UI_Guidelines_BlackBerry_Smartphones_7_1.pdf), August 14, 2013. Document ID `SWD-20130814110800966`.

Original publication © 2013 BlackBerry. All rights reserved. Trademarks belong to their respective owners. This independent project has no affiliation with or endorsement from BlackBerry. The AI-assisted extraction and paraphrase may contain errors. Consult the original guide for definitive details.

The original PDF and illustrations are excluded. For local reference, you can place a copy of the PDF at `references/blackberry-7.1.pdf`.

Related skills cover [BlackBerry 10](https://github.com/ignativsryan/cascades-ui) and [BlackBerry PlayBook](https://github.com/ignativsryan/playbook-ui).
