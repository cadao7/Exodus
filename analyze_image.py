from PIL import Image
import os

img_path = r"c:\Users\cadao\Downloads\Nova pasta\PNG\adam-and-eve-offering-apple-vector-27534579.png"
if os.path.exists(img_path):
    with Image.open(img_path) as img:
        print(f"Format: {img.format}")
        print(f"Size: {img.size}")
        print(f"Mode: {img.mode}")
else:
    print("File not found")
