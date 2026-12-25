# One image entry for make.fun: Dog Pretending It Never Touched the Sofa
# Cushion. Copies the bundled 1024x1024 image to /output/entry.png.
# The image is an original AI-generated photo of a golden retriever sitting
# proudly amid exploded sofa cushion fluff, acting completely innocent:
# white stuffing everywhere, torn fabric, muddy paw prints on the cushion,
# and the dog's eyes glancing sideways as if nothing happened.
import shutil
from pathlib import Path

SRC = Path(__file__).resolve().parent / "entry.png"
DST = Path("/output/entry.png")

DST.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SRC, DST)
