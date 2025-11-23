# VIEWER ASCII

import asciiart as a
import argparse


parser = argparse.ArgumentParser()
parser.add_argument("filename", type=str, help="filename ascii picture to show")
args = parser.parse_args()

sky = a.AsciiArt(args.filename)

print(f"\x1b[0mwidth = {sky.width}  height = {sky.height}")
for y in range(sky.height):
    for x in range(sky.width):
        print(f"\x1b[38;2;{sky.cbuf[(y * sky.width + x) * 3]};{sky.cbuf[(y * sky.width + x) * 3 + 1]};{sky.cbuf[(y * sky.width + x) * 3 + 2]}m{chr(sky.buf[y * sky.width + x])}", end="")
    print()
print("\x1b[0m")
