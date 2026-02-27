from PIL import Image
import numpy as np
from glob import glob
import os, shutil
from pathlib import Path

for study in range(1,9):

    study_name = f'study_textures_{study}'
    print(study_name)
    path = Path(study_name)
    if path.is_dir():
        shutil.rmtree(study_name)
    path.mkdir()

    line_textures = glob(f'Line_Study_2_26/*{study}.png')
    for line_texture in line_textures:
        texture_name = line_texture.split('/')[-1]
        img = Image.open(line_texture).convert('RGBA')
        pixels = np.array(img)
        pixels[:,:,3] = 255 - pixels[:,:,0]
        img2 = Image.fromarray(pixels, 'RGBA')
        img2.save(f'{study_name}/{texture_name}')
        
