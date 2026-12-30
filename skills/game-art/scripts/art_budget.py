"""Camera, pixel fit, SDR contrast and texture arithmetic. No engine dependency."""
import argparse
import json
import math
import re


def size(text):
    if not re.fullmatch(r'[1-9][0-9]{0,6}x[1-9][0-9]{0,6}', text):
        raise argparse.ArgumentTypeError('use WIDTHxHEIGHT in positive whole pixels')
    return tuple(int(n) for n in text.split('x'))


def positive(text):
    if not re.fullmatch(r'[+]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?', text):
        raise argparse.ArgumentTypeError('enter a positive decimal')
    n = float(text)
    if not (math.isfinite(n) and 1e-12 <= n <= 1e9):
        raise argparse.ArgumentTypeError('enter a finite value from 1e-12 to 1e9')
    return n


def rgb(text):
    if not re.fullmatch(r'#?[0-9A-Fa-f]{6}', text):
        raise argparse.ArgumentTypeError('enter a six-digit sRGB color such as FFFFFF')
    return tuple(bytes.fromhex(text.lstrip('#')))


def fit(source, output):
    w, h = source
    W, H = output
    k = min(W // w, H // h)
    if not k:
        return {'integer_scale': None, 'fits': False,
                'reason': 'Output is smaller than the source. Choose a smaller canvas or another scaling policy.'}
    x, y = W - w*k, H - h*k
    return {'fits': True, 'integer_scale': k, 'image_px': [w*k, h*k],
            'padding_ltrb_px': [x//2, y//2, x-x//2, y-y//2]}


def texture(dimensions, mode, mipmaps):
    # Per-level allocation in whole blocks only. No alignment, driver overhead, copies or streaming.
    w, h = dimensions
    bw, bh, bs = {'rgba8': (1, 1, 4), 'r8': (1, 1, 1),
                  '4x4-8': (4, 4, 8), '4x4-16': (4, 4, 16)}[mode]
    levels = []
    while True:
        levels.append(((w+bw-1)//bw) * ((h+bh-1)//bh) * bs)
        if not mipmaps or (w == 1 and h == 1):
            break
        w, h = max(1, w//2), max(1, h//2)
    return {'level_bytes': levels, 'total_bytes': sum(levels), 'total_MiB': sum(levels)/1048576}


def project(output, height, span=None, fov=None, depth=None):
    if span is None:
        if fov is None or depth is None or not 0 < fov < 180:
            raise ValueError('perspective requires vertical field of view in (0,180) and positive depth')
        span = 2 * depth * math.tan(math.radians(fov)/2)
    elif fov is not None or depth is not None:
        raise ValueError('use either an orthographic span or perspective FOV and depth')
    density = output[1] / span
    return {'px_per_world_unit': density, 'projected_height_px': height*density}


def contrast(a, b):
    def luminance(color):
        def linear(n):
            c = n/255
            return c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4
        return sum(w*linear(n) for w, n in zip((0.2126, 0.7152, 0.0722), color))
    lo, hi = sorted((luminance(a), luminance(b)))
    return {'lighter_luminance': hi, 'darker_luminance': lo, 'ratio': (hi+0.05)/(lo+0.05)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='mode', required=True)
    p = sub.add_parser('fit', help='Largest integer scale with letterboxing')
    p.add_argument('source', type=size)
    p.add_argument('output', type=size)
    p = sub.add_parser('texture', help='One 2D texture. 4x4-8 and 4x4-16 denote bytes per block')
    p.add_argument('dimensions', type=size)
    p.add_argument('format', choices=['rgba8', 'r8', '4x4-8', '4x4-16'])
    p.add_argument('--mips', action='store_true')
    p = sub.add_parser('project', help='Screen-parallel object at fixed depth, units must match')
    p.add_argument('output', type=size)
    p.add_argument('height', type=positive)
    p.add_argument('--span', type=positive, help='Orthographic vertical span in world units')
    p.add_argument('--fov', type=positive, help='Perspective vertical field of view in degrees')
    p.add_argument('--depth', type=positive, help='Distance along the camera forward axis')
    p = sub.add_parser('contrast', help='Opaque SDR sRGB samples, after composition')
    p.add_argument('foreground', type=rgb)
    p.add_argument('background', type=rgb)
    a = parser.parse_args()
    try:
        if a.mode == 'fit':
            result = fit(a.source, a.output)
        elif a.mode == 'texture':
            result = texture(a.dimensions, a.format, a.mips)
        elif a.mode == 'project':
            result = project(a.output, a.height, a.span, a.fov, a.depth)
        else:
            result = contrast(a.foreground, a.background)
        print(json.dumps(result, allow_nan=False))
    except (ValueError, ArithmeticError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
