#! /bin/bash

echo 'import rasterio' > pcode
echo 'with rasterio.open("basemap.tiff") as src:' >> pcode
echo '   b = src.bounds' >> pcode
echo '   print(int(b.top), int(b.bottom), int(b.right), int(b.left))' >> pcode

bounds=`python3 pcode`
IFS=' ' read -r -a extents <<< $bounds

cmd="pvpython render.py"
cmd="$cmd top=${extents[0]}"
cmd="$cmd bottom=${extents[1]}"
cmd="$cmd right=${extents[2]}"
cmd="$cmd left=${extents[3]}"
cmd="$cmd width=2048"

eval $cmd
