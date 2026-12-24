from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from graphic.consts import MODEL_FG, MODEL_BG
from matplotlib.figure import Figure
import numpy as np
import os
import re


def make_model(geometry, shape, size):
    adjust_top = 1

    if geometry == "p":
        x, y = map(int, size.split('x'))
        z = 1
        voxels = np.ones((x, y, z), dtype=bool)

        if shape == "s":
            voxels[3:-3, 3:-3, :] = False

    if geometry == "s":
        x, y, z = map(int, size.split('x'))
        voxels = np.ones((x, y, z), dtype=bool)
    
        if shape == "t":
            voxels[1:-1, 1:-1, :] = False
        elif shape == "s":
            adjust_top = 0.95
            for s in range(1, x):
                voxels[s, 0:s, :] = False

    colors = np.full(voxels.shape, MODEL_FG, dtype=object)

    fig = Figure(figsize=(3, 2), facecolor=MODEL_BG, dpi=100)
    ax = fig.add_subplot(111, projection="3d")
    ax.axis("off")
    ax.set_box_aspect((x, y, z))
    ax.set_facecolor((1,1,1,0))
    fig.subplots_adjust(left=0, right=1, bottom=0, top=adjust_top)
    ax.voxels(voxels, facecolors=colors)

    file = os.path.join(settings.BASE_DIR, "graphic", "static", "graphic", "images", f"{geometry}_{shape}_{size}.png")
    fig.savefig(file, format='png')


class Command(BaseCommand):
    help = 'make model.'

    def add_arguments(self, parser):
        parser.add_argument('geometry', choices=['p', 's'], help='geometry: p=plane, s=solid')
        parser.add_argument('shape', choices=['r', 's', 't'], help='shape: r=rectangular, s=stair, t=tube')
        parser.add_argument('size', type=str, help='size: X x Y x Z (e.g., 5x4x3)')
        
    def handle(self, *args, **options):
        if options['geometry'] == 'p':
            if options['shape'] == 't':
                raise CommandError('Invalid shape for plane geometry. Rectangle (r) or Square (s) are allowed.')

            if not re.fullmatch(r"[0-9]+x[0-9]+", options['size']):
                raise CommandError('Invalid size format. Use XxY (e.g., 10x6).')

        elif options['geometry'] == 's':
            if not re.fullmatch(r"[0-9]+x[0-9]+x[0-9]+", options['size']):
                raise CommandError('Invalid size format. Use XxYxZ (e.g., 5x4x3).')

        make_model(options['geometry'], options['shape'], options['size'])

# python3 manage.py mkmodel p r 10x6
# python3 manage.py mkmodel p r 12x5
# python3 manage.py mkmodel p r 15x4
# python3 manage.py mkmodel p r 20x3
# python3 manage.py mkmodel p s 8x8

# python3 manage.py mkmodel s r 5x4x3
# python3 manage.py mkmodel s r 6x5x2
# python3 manage.py mkmodel s r 10x3x2
# python3 manage.py mkmodel s t 9x3x3
# python3 manage.py mkmodel s t 7x5x3
# python3 manage.py mkmodel s t 5x3x5
# python3 manage.py mkmodel s s 5x5x4
# python3 manage.py mkmodel s s 4x4x6
# python3 manage.py mkmodel s s 3x3x10
