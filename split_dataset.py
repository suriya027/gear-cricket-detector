import os
import random
import shutil

# ─── Paths ───────────────────────────────────────────────────────────────────
BASE        = r"C:\Users\SURIYA\Downloads\gear"
IMG_TRAIN   = os.path.join(BASE, "images", "Train")
IMG_VAL     = os.path.join(BASE, "images", "Val")
LBL_TRAIN   = os.path.join(BASE, "labels", "Train")
LBL_VAL     = os.path.join(BASE, "labels", "Val")

# ─── Gather all images currently in Train ────────────────────────────────────
all_images = [f for f in os.listdir(IMG_TRAIN) if f.lower().endswith((".jpg", ".jpeg", ".png"))]
print(f"Total images found in Train: {len(all_images)}")

# ─── Shuffle and split 80 / 20 ───────────────────────────────────────────────
random.seed(42)          # fixed seed → reproducible split
random.shuffle(all_images)

split_idx  = int(len(all_images) * 0.8)
train_imgs = all_images[:split_idx]
val_imgs   = all_images[split_idx:]

print(f"  → Keeping in Train : {len(train_imgs)} images")
print(f"  → Moving  to Val   : {len(val_imgs)}   images")

# ─── Move val images (and their labels) from Train → Val ─────────────────────
moved_imgs   = 0
moved_labels = 0
missing_labels = []

for img_name in val_imgs:
    src_img = os.path.join(IMG_TRAIN, img_name)
    dst_img = os.path.join(IMG_VAL,   img_name)
    shutil.move(src_img, dst_img)
    moved_imgs += 1

    # Move matching label file (same stem, .txt extension)
    stem     = os.path.splitext(img_name)[0]
    lbl_name = stem + ".txt"
    src_lbl  = os.path.join(LBL_TRAIN, lbl_name)
    dst_lbl  = os.path.join(LBL_VAL,   lbl_name)

    if os.path.exists(src_lbl):
        shutil.move(src_lbl, dst_lbl)
        moved_labels += 1
    else:
        missing_labels.append(lbl_name)

# ─── Summary ─────────────────────────────────────────────────────────────────
print(f"\n✅ Done!")
print(f"   Images  moved to Val : {moved_imgs}")
print(f"   Labels  moved to Val : {moved_labels}")

if missing_labels:
    print(f"\n⚠️  {len(missing_labels)} image(s) had no matching label file:")
    for m in missing_labels:
        print(f"     {m}")

# Final counts
print(f"\nFinal image counts:")
print(f"  images/Train : {len(os.listdir(IMG_TRAIN))}")
print(f"  images/Val   : {len(os.listdir(IMG_VAL))}")
print(f"  labels/Train : {len(os.listdir(LBL_TRAIN))}")
print(f"  labels/Val   : {len(os.listdir(LBL_VAL))}")
