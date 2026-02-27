# state file generated using paraview version 5.11.2
import paraview
paraview.compatibility.major = 5
paraview.compatibility.minor = 11

#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

import sys
from glob import glob

for i in sys.argv[1:]:
  a,b = i.split('=')
  if a == 'left': left = int(b)
  elif a == 'right': right = int(b)
  elif a == 'top': top = int(b)
  elif a == 'bottom': bottom = int(b)
  elif a == 'width': width = int(b)
  else:
    print(f'bad arg: {i}')
    sys.exit(1)
       
y0 = bottom
x0 = left
X = right - left
Y = top - bottom

k = width / X

# ----------------------------------------------------------------
# setup views used in the visualization
# ----------------------------------------------------------------

# get the material library
materialLibrary1 = GetMaterialLibrary()

# Create a new 'Render View'
renderView1 = CreateView('RenderView')
renderView1.ViewSize = [2008, 2004]
renderView1.InteractionMode = '2D'
renderView1.AxesGrid = 'GridAxes3DActor'
renderView1.CenterOfRotation = [-10878522.642860552, 3545459.8972938806, 0.0]
renderView1.StereoType = 'Crystal Eyes'
renderView1.CameraPosition = [-10878522.642860552, 3545459.8972938806, 57358.34602520093]
renderView1.CameraFocalPoint = [-10878522.642860552, 3545459.8972938806, 0.0]
renderView1.CameraFocalDisk = 1.0
renderView1.CameraParallelScale = 2770.3972314653665
renderView1.BackEnd = 'OSPRay raycaster'
renderView1.OSPRayMaterialLibrary = materialLibrary1

wpx = int(round(X * k))
hpx = int(round(Y * k))
renderView1.ViewSize = [wpx, hpx]

# Orthographic top-down camera
renderView1.CameraParallelProjection = 1
renderView1.CameraFocalPoint = [x0 + X/2.0, y0 + Y/2.0, 0.0]
renderView1.CameraPosition   = [x0 + X/2.0, y0 + Y/2.0, 1.0]   # any +Z works in parallel proj
renderView1.CameraViewUp     = [0.0, 1.0, 0.0]
renderView1.CameraParallelScale = Y / 2.0

SetActiveView(None)

# ----------------------------------------------------------------
# setup view layouts
# ----------------------------------------------------------------

# create new layout object 'Layout #1'
layout1 = CreateLayout(name='Layout #1')
layout1.AssignView(0, renderView1)
layout1.SetSize(2008, 2004)

# ----------------------------------------------------------------
# restore active view
SetActiveView(renderView1)
# ----------------------------------------------------------------

# ----------------------------------------------------------------
# setup the data processing pipelines
# ----------------------------------------------------------------

# create a new 'XML Image Data Reader'
basemapvti = XMLImageDataReader(registrationName='basemap.vti', FileName=['/Users/gda/AIcode/basemap.vti'])
basemapvti.PointArrayStatus = ['ImageScalars', 'TCoords']
basemapvti.TimeArray = 'None'

# ----------------------------------------------------------------
# setup the visualization in view 'renderView1'
# ----------------------------------------------------------------

# show data from basemapvti
basemapvtiDisplay = Show(basemapvti, renderView1, 'UniformGridRepresentation')

# a texture
basemap = CreateTexture('/Users/gda/AIcode/basemap.png')

# trace defaults for the display properties.
basemapvtiDisplay.Representation = 'Surface'
basemapvtiDisplay.ColorArrayName = ['POINTS', '']
basemapvtiDisplay.SelectTCoordArray = 'TCoords'
basemapvtiDisplay.SelectNormalArray = 'None'
basemapvtiDisplay.SelectTangentArray = 'None'
basemapvtiDisplay.Texture = basemap
basemapvtiDisplay.OSPRayScaleArray = 'ImageScalars'
basemapvtiDisplay.OSPRayScaleFunction = 'PiecewiseFunction'
basemapvtiDisplay.SelectOrientationVectors = 'ImageScalars'
basemapvtiDisplay.ScaleFactor = 1712.1894335880877
basemapvtiDisplay.SelectScaleArray = 'None'
basemapvtiDisplay.GlyphType = 'Arrow'
basemapvtiDisplay.GlyphTableIndexArray = 'ImageScalars'
basemapvtiDisplay.GaussianRadius = 85.60947167940438
basemapvtiDisplay.SetScaleArray = ['POINTS', 'ImageScalars']
basemapvtiDisplay.ScaleTransferFunction = 'PiecewiseFunction'
basemapvtiDisplay.OpacityArray = ['POINTS', 'ImageScalars']
basemapvtiDisplay.OpacityTransferFunction = 'PiecewiseFunction'
basemapvtiDisplay.DataAxesGrid = 'GridAxesRepresentation'
basemapvtiDisplay.PolarAxes = 'PolarAxesRepresentation'
basemapvtiDisplay.ScalarOpacityUnitDistance = 523.2503314701551
basemapvtiDisplay.OpacityArrayName = ['POINTS', 'ImageScalars']
basemapvtiDisplay.ColorArray2Name = ['POINTS', 'ImageScalars']
basemapvtiDisplay.IsosurfaceValues = [0.0]
basemapvtiDisplay.SliceFunction = 'Plane'
basemapvtiDisplay.SelectInputVectors = [None, '']
basemapvtiDisplay.WriteLog = ''

# init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
basemapvtiDisplay.ScaleTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.1757813367477812e-38, 1.0, 0.5, 0.0]

# init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
basemapvtiDisplay.OpacityTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.1757813367477812e-38, 1.0, 0.5, 0.0]

# init the 'Plane' selected for 'SliceFunction'
basemapvtiDisplay.SliceFunction.Origin = [-10878522.642860552, 3545459.8972938806, 0.0]

route_properties = []

for i,j in enumerate(glob("route_*vtu")):
    # create a new 'XML Unstructured Grid Reader'
    route_0vtu = XMLUnstructuredGridReader(FileName=[j])
    route_0vtu.PointArrayStatus = ['TCoords']
    route_0vtu.TimeArray = 'None'

    # show data from route_0vtu
    route_0vtuDisplay = Show(route_0vtu, renderView1, 'UnstructuredGridRepresentation')


    # trace defaults for the display properties.
    route_0vtuDisplay.Representation = 'Surface'
    route_0vtuDisplay.ColorArrayName = [None, '']
    route_0vtuDisplay.SelectTCoordArray = 'TCoords'
    route_0vtuDisplay.SelectNormalArray = 'None'
    route_0vtuDisplay.SelectTangentArray = 'None'
    # route_0vtuDisplay.Texture = line
    route_0vtuDisplay.OSPRayScaleArray = 'TCoords'
    route_0vtuDisplay.OSPRayScaleFunction = 'PiecewiseFunction'
    route_0vtuDisplay.SelectOrientationVectors = 'None'
    route_0vtuDisplay.ScaleFactor = 1374.4
    route_0vtuDisplay.SelectScaleArray = 'None'
    route_0vtuDisplay.GlyphType = 'Arrow'
    route_0vtuDisplay.GlyphTableIndexArray = 'None'
    route_0vtuDisplay.GaussianRadius = 68.72
    route_0vtuDisplay.SetScaleArray = ['POINTS', 'TCoords']
    route_0vtuDisplay.ScaleTransferFunction = 'PiecewiseFunction'
    route_0vtuDisplay.OpacityArray = ['POINTS', 'TCoords']
    route_0vtuDisplay.OpacityTransferFunction = 'PiecewiseFunction'
    route_0vtuDisplay.DataAxesGrid = 'GridAxesRepresentation'
    route_0vtuDisplay.PolarAxes = 'PolarAxesRepresentation'
    route_0vtuDisplay.ScalarOpacityUnitDistance = 14888.404013274894
    route_0vtuDisplay.OpacityArrayName = ['POINTS', 'TCoords']
    route_0vtuDisplay.SelectInputVectors = [None, '']
    route_0vtuDisplay.WriteLog = ''

    # init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
    route_0vtuDisplay.ScaleTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 9.893250465393066, 1.0, 0.5, 0.0]

    # init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
    route_0vtuDisplay.OpacityTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 9.893250465393066, 1.0, 0.5, 0.0]

    route_properties.append(route_0vtuDisplay)

# ----------------------------------------------------------------
# restore active source
SetActiveSource(route_0vtu)
# ----------------------------------------------------------------

from pathlib import Path
from itertools import permutations
import shutil

permutations = list(permutations([0, 1, 2, 3]))

for study in glob('study_textures_*'):

    study_num = study.split('_')[-1]

    textures = []
    for texture in glob(f'{study}/*png'):
        textures.append(CreateTexture(texture))

    study_name = f'study_images_{study_num}'
    print(study_name)
    path = Path(study_name)
    if path.is_dir():
        shutil.rmtree(study_name)
    path.mkdir()

    for pnum,permutation in enumerate(permutations):

        for i,j in enumerate(permutation):
              route_properties[i].Texture = textures[j]

        SaveScreenshot(f'{study_name}/permutation_{pnum}.png')
        print(f'{study_name} permutation {pnum} done')

