from pathlib import Path
from PIL import Image

DATASET_DIR = Path("data/dataset")

bad_files = []

for img_path in DATASET_DIR.rglob("*.*"):
    if img_path.suffix.lower() in [".jpg", ".jpeg", ".png"]:
        try:
            with Image.open(img_path) as img:
                img.verify()  # Check integrity
        except Exception as e:
            print(f"Corrupted image: {img_path} ({e})")
            bad_files.append(img_path)

# Delete bad files
for bf in bad_files:
    try:
        bf.unlink()
        print(f"Deleted: {bf}")
    except Exception as e:
        print(f"Could not delete {bf}: {e}")

print(f"✅ Done. Removed {len(bad_files)} corrupted images.")
