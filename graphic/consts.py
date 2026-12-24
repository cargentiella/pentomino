# -*- coding: utf-8 -*-

PALLET = [
    '#ffdc00', # f: yellow
    '#e95464', # i: rose
    '#7f1184', # l: royal purple
    '#00885a', # n: viridian
    '#00a1e9', # p: cyan
    '#9a0d7c', # t: framboise
    '#00afcc', # u: turquoise blue
    '#d70035', # v: carmine
    '#ee7800', # w: orange
    '#f39800', # x: marigold
    '#fcc800', # y: chrome yellow
    '#65ab31', # z: meadow green
]
MODEL_FG = '#fffff9' # milky white
MODEL_BG = '#7d7b83' # dove gray

GEOMETRY = {
    'p': 'plane',
    's': 'solid',
}
SHAPE = {
    ('p', 'r'): 'rectangle',
    ('p', 's'): 'square',
    ('s', 'r'): 'rectangular',
    ('s', 's'): 'stair',
    ('s', 't'): 'tube',
}

NUM_OF_SOLUTIONS = {
    'p_r_10x6.txt': 9356,
    'p_r_12x5.txt': 4040,
    'p_r_15x4.txt': 1472,
    'p_r_20x3.txt': 8,
    'p_s_8x8.txt': 520,
    's_r_5x4x3.txt': 31520,
    's_r_6x5x2.txt': 2112,
    's_r_10x3x2.txt': 96,
    's_s_5x5x4.txt': 548,
    's_s_4x4x6.txt': 1116,
    's_s_3x3x10.txt': 36,
    's_t_4x4x5.txt': 0,
    's_t_5x3x5.txt': 1488,
    's_t_6x6x3.txt': 0,
    's_t_7x5x3.txt': 8,
    's_t_8x4x3.txt': 0,
    's_t_9x3x3.txt': 24,
}
