# Copyright (C) 2025 Maryam Sheikh (Mahid Sheikh)
# 
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
# 
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
# 
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.

# This script is designed to scale JPEG-XL images to half the pixel
# resolution, to make them easier to fit in a larger image (without
# requiring absurd resolution sizes)

from pathlib import Path
import sys

import pillow_jxl
from PIL import Image

INPUT_IMAGE_SIZE = (3000, 3000)
OUTPUT_IMAGE_SIZE = (1500, 1500)

def main() -> None:
    if len(sys.argv) < 4:
        print("Must supply file path and output folder")
        return
    elif len(sys.argv) > 4:
        print("Too many arguments")
        return

    input_path = Path(sys.argv[1])
   
    output_path = None
    try:
        output_dir = sys.argv[sys.argv.index('-o')+1:]
        if len(output_dir) != 1:
            print(output_dir)
            print("Only one folder can be passed as the output!")
            return
        output_path = Path(output_dir[0], input_path.name)
    except ValueError:
        print("-o was not passed!")
        return

    if not input_path.exists():
        print(f"{str(input_path)} does not exist!")
        return
    elif input_path.is_dir():
        print(f"{str(input_path)} is a directory, not a file")
        return
    elif input_path.suffix != '.jxl':
        print(f"{str(input_path)} must be a JPEG-XL image!")
        return

    with Image.open(input_path) as f:
        if f.size != INPUT_IMAGE_SIZE:
            print(f"{str(input_path)} must be {INPUT_IMAGE_SIZE[0]}x{INPUT_IMAGE_SIZE[1]}")
            return
        f.thumbnail(OUTPUT_IMAGE_SIZE)
        f.save(output_path)

if __name__ == "__main__":
    main()
