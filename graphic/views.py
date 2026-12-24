# -*- coding: utf-8 -*-
from .consts import PALLET, GEOMETRY, SHAPE, NUM_OF_SOLUTIONS
from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import TemplateView
from matplotlib.colors import ListedColormap
from matplotlib.figure import Figure
from matplotlib.animation import FuncAnimation, PillowWriter
import io
import matplotlib
import numpy as np
import os
import tempfile
matplotlib.use('Agg')


class IndexView(TemplateView):
    template_name = 'index.html'


class GraphView(TemplateView):
    template_name = 'graph.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        geometry = self.request.GET.get('geometry', 'p')
        shape = self.request.GET.get('shape', 'r')
        size = self.request.GET.get('size', '10x6')
        file = geometry + '_' + shape + '_' + size + '.txt'

        context['geometry'] = GEOMETRY[geometry]
        context['shape'] = SHAPE[(geometry, shape)]
        context['size'] = size
        context['file'] = file
        context['count'] = NUM_OF_SOLUTIONS[file]

        return context


def api_image(request):
    geometry = request.GET.get('geometry', 'p')
    shape = request.GET.get('shape', 'r')

    if geometry == 'p':
        if shape not in ('r', 's'):
            shape = 'r'

        try:
            x, y = map(int, request.GET.get('size', '10x6').split('x'))
            z = 1
            solution = [int(s, 16) for s in request.GET.get('solution')]
        except (ValueError, TypeError):
            x, y, z = 10, 6, 1
            solution = [1,1,1,1,1,2,2,2,2,2,3,3,3,3,3,4,4,4,4,4,5,5,5,5,5,6,6,6,6,6,7,7,7,7,7,8,8,8,8,8,9,9,9,9,9,10,10,10,10,10,11,11,11,11,11,12,12,12,12,12]

    else:
        if shape not in ('r', 's', 't'):
            shape = 'r'

        try:
            x, y, z = map(int, request.GET.get('size', '6x5x2').split('x'))
            solution = [int(s, 16) for s in request.GET.get('solution')]
        except (ValueError, TypeError):
            x, y, z = 5, 4, 3
            solution = [1,1,1,1,1,2,2,2,2,2,3,3,3,3,3,4,4,4,4,4,5,5,5,5,5,6,6,6,6,6,7,7,7,7,7,8,8,8,8,8,9,9,9,9,9,10,10,10,10,10,11,11,11,11,11,12,12,12,12,12]

    voxel = np.array(solution).reshape(x, y, z)
    voxel = np.flip(voxel, axis=1)

    cmap = ListedColormap(PALLET)  
    colors = np.zeros(voxel.shape + (4,))
    for piece in range(1, 13):
        colors[voxel == piece] = cmap(piece - 1)

    fig = Figure(figsize=(6, 7), dpi=100)
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax = fig.add_subplot(111, projection='3d')
    ax.axis("off")
    ax.set_box_aspect((x, y, z))

    voxelarray = (voxel > 0)

    ax.voxels(voxelarray, facecolors=colors)

    with io.BytesIO() as buf:
        fig.savefig(buf, format='png')
        png_bytes = buf.getvalue()

    response = HttpResponse(png_bytes, content_type='image/png')
    response['Cache-Control'] = 'no-store'
    return response


def api_movie(request):
    geometry = request.GET.get('geometry', 'p')
    shape = request.GET.get('shape', 'r')

    if geometry == 'p':
        if shape not in ('r', 's'):
            shape = 'r'

        try:
            x, y = map(int, request.GET.get('size', '10x6').split('x'))
            z = 1
            solution = [int(s, 16) for s in request.GET.get('solution')]
        except (ValueError, TypeError):
            x, y, z = 10, 6, 1
            solution = [1,1,1,1,1,2,2,2,2,2,3,3,3,3,3,4,4,4,4,4,5,5,5,5,5,6,6,6,6,6,7,7,7,7,7,8,8,8,8,8,9,9,9,9,9,10,10,10,10,10,11,11,11,11,11,12,12,12,12,12]

    else:
        if shape not in ('r', 's', 't'):
            shape = 'r'

        try:
            x, y, z = map(int, request.GET.get('size', '6x5x2').split('x'))
            solution = [int(s, 16) for s in request.GET.get('solution')]
        except (ValueError, TypeError):
            x, y, z = 5, 4, 3
            solution = [1,1,1,1,1,2,2,2,2,2,3,3,3,3,3,4,4,4,4,4,5,5,5,5,5,6,6,6,6,6,7,7,7,7,7,8,8,8,8,8,9,9,9,9,9,10,10,10,10,10,11,11,11,11,11,12,12,12,12,12]

    voxel = np.array(solution).reshape(x, y, z)
    voxel = np.flip(voxel, axis=1)

    order = [p for p in dict.fromkeys(solution) if 1 <= p <= 12]

    cmap = ListedColormap(PALLET)
    colors = np.zeros(voxel.shape + (4,))
    for piece in range(1, 13):
        colors[voxel == piece] = cmap(piece - 1)

    fig = Figure(figsize=(6, 7), dpi=100)
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax = fig.add_subplot(111, projection='3d')

    ax.axis("off")
    ax.set_box_aspect((x, y, z))
    voxelarray = (voxel > 0)
    ax.voxels(voxelarray, facecolors=colors)
    xmin, xmax = ax.get_xlim()
    ymin, ymax = ax.get_ylim()
    zmin, zmax = ax.get_zlim()

    def update(frame):
        ax.cla()
        ax.axis("off")
        ax.set_xlim(xmin, xmax)
        ax.set_ylim(ymin, ymax)
        ax.set_zlim(zmin, zmax)
        ax.set_box_aspect((x, y, z))

        current_pieces = order[:frame + 1]
        mask = np.isin(voxel, current_pieces)

        ax.voxels(mask, facecolors=colors, alpha=0.9)

    ani = FuncAnimation(fig, update, frames=len(order), interval=1000, repeat=True)

    with tempfile.NamedTemporaryFile(suffix=".gif", delete=False) as tmp:
        tmp_path = tmp.name

    try:
        ani.save(tmp_path, writer=PillowWriter(fps=1))
        with open(tmp_path, "rb") as f:
            gif_bytes = f.read()
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

    response = HttpResponse(gif_bytes, content_type='image/gif')
    response['Cache-Control'] = 'no-store'
    return response
