"""
Dataset Statistics Tool
Shows the number of images in each dataset split.
"""
import os
from pathlib import Path

def count_images(directory):
    """Count images in a directory."""
    valid_exts = ('.jpg', '.jpeg', '.png', '.bmp', '.gif')
    if not os.path.exists(directory):
        return 0
    return len([f for f in os.listdir(directory) if f.lower().endswith(valid_exts)])

def main():
    """Display dataset statistics."""
    dataset_dir = Path("data/dataset")
    
    splits = ["train", "val", "test"]
    classes = ["flood", "no_flood"]
    
    print("\n" + "="*50)
    print("DATASET STATISTICS")
    print("="*50)
    
    total_images = 0
    
    for split in splits:
        print(f"\n{split.upper()}:")
        split_total = 0
        
        for cls in classes:
            path = dataset_dir / split / cls
            count = count_images(path)
            split_total += count
            total_images += count
            
            status = "✓" if count > 0 else "✗"
            print(f"  {status} {cls:12s}: {count:5d} images")
        
        print(f"  {'Total':12s}: {split_total:5d} images")
    
    print("\n" + "="*50)
    print(f"TOTAL IMAGES: {total_images}")
    print("="*50 + "\n")

if __name__ == "__main__":
    main()
