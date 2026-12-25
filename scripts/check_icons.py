"""Check OS 7 launcher PNGs before applying the shadow and glow. Requires Pillow."""
import argparse
import csv
from pathlib import Path
import sys

from PIL import Image


def inspect_icon(path, target, cutoff):
    with Image.open(path) as image:
        if image.format != 'PNG' or image.size != (target, target):
            return ['FAIL canvas or format']
        if image.mode not in ('RGB', 'RGBA') or image.info.get('transparency') is not None:
            return ['CHECK export as RGBA for measurement']
        if image.mode == 'RGB':
            return ['CHECK opaque image, need transparent object layer']
        mask = image.getchannel('A').point(lambda a: 255 if a >= cutoff else 0)
        box = mask.getbbox()
        if not box:
            return ['FAIL empty layer']
        x, y, right, bottom = box
        width, height = right - x, bottom - y
        dx, dy = (x + right - target) / 2, (y + bottom - target) / 2
        extent = max(width, height) / target
        verdict = 'PASS geometry'
        if extent > .81:
            verdict = 'FAIL exceeds 81%'
        elif extent > .72 or max(abs(dx), abs(dy)) > .5:
            verdict = 'CHECK visual weight and position'
        return [verdict, width, height, round(100 * extent, 2), dx, dy]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--size', type=int, required=True, choices=(46, 68, 92))
    parser.add_argument('--alpha', type=int, default=128, help='Opacity threshold from 1 to 255')
    parser.add_argument('files', nargs='+', type=Path)
    args = parser.parse_args()
    if not 1 <= args.alpha <= 255:
        parser.error('alpha must be from 1 to 255')
    out = csv.writer(sys.stdout)
    out.writerow(['file', 'canvas_px', 'result', 'width_px', 'height_px', 'max_percent', 'dx_px', 'dy_px'])
    failed = False
    for path in args.files:
        try:
            result = inspect_icon(path, args.size, args.alpha)
        except (OSError, ValueError) as exc:
            result = ['FAIL ' + str(exc)]
        out.writerow([path.name, args.size] + result + [''] * (6 - len(result)))
        failed |= result[0].startswith('FAIL')
    return int(failed)


if __name__ == '__main__':
    sys.exit(main())

