# Devices and icon production

Use pp. 15–17 for display/input, p. 26 for touch, pp. 92–94 for asset sizes and pp. 94–97 for rendering. All dimensions below are pixels. Use the actual orientation of the application.

| Model | Screen | App square | Banner mark | Title square |
| --- | --- | ---: | --- | ---: |
| Curve 9220, 9310, 9320 | 320 × 240 | 46 | 17 × 15 | 13 |
| 9720, 9620, Bold 9790, Curve 9350, 9360, 9380 | 480 × 360 or rotated | 68 | 25 × 22 | 19 |
| Bold 9900, 9930 | 640 × 480 | 92 | 33 × 29 | 25 |
| Torch 9810 | 480 × 640 | 92 | 33 × 29 | 25 |
| Torch 9850, 9860 | 480 × 800 | 92 | 33 × 29 | 25 |

Leave 2 px at top, left and right of title indicators. Indicators face forward and read in two dimensions. The 9620 and listed Curves except 9380 lack touch. All listed devices have a trackpad. Account for a slider keyboard on 9810 and virtual input on 9850/9860.

Aim for 7 mm touch height with 5.5 mm as the lower bound. Multiply millimeters by ppi / 25.4 and round minimums upward. On a Bold 9900 this gives 80 px preferred and 63 px minimum. Extend hit areas independently from visible glyphs. Check spacing, clipping, rotation and keyboard overlap.

## Launcher artwork

1. Choose one recognizable, culturally legible object. Use a limited palette and a front-facing orthographic silhouette. Keep the object aligned with its neighbors. Avoid embedded text and numbers. The illustrated live calendar is a special example.
2. Keep the main visual weight within a centered **72%** region of the canvas. Only small parts should extend beyond that. The whole object must fit within **81%**. At 92 px this means 66.24 and 74.52 px respectively. At 68 px these become 48.96 and 55.08 px, at 46 px 33.12 and 37.26 px. Review optical weight separately from the geometric bounds. Measure the solid layer independently of halo and shadow.
3. Suggest volume through directional highlights, material texture and shading. Frame tinted glass, texture charcoal leather and show contrasting stitches, use fine grain and highlights at metal seams. Avoid a wholly gray object that reads as disabled. Add paper ruling or perforations, crisp folded edges or soft curled shadows. Pair curved fading light with a surface reflecting it.
4. Include a subtle outer glow and a drop shadow for contrast. Keep the canvas within the model limit. Export PNG with 24-bit RGB color and transparency as needed. Inspect each requested size against both dark and pale backgrounds. Simplify tiny details when reducing.

## Optional geometry check

With Pillow installed, run `python3 scripts/check_icons.py --size 92 path/to/solid/*.png` from the skill directory. Supply transparent object layers before adding shadow and glow. Use the correct size for each batch. The report gives the bounding box, greatest extent as a percentage and offsets from center. Alpha 128 and the half-pixel alignment warning are diagnostic choices. Review semitransparent glass and legitimate small extensions by eye. A geometry pass cannot establish visual fidelity.
