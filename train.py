from ultralytics import YOLO
import glob
import os

def train_model():
    # 1. Auto-detect latest run to resume from last.pt
    run_dirs = glob.glob('runs/detect/train*')
    if run_dirs:
        latest   = max(run_dirs, key=os.path.getmtime)
        last_pt  = os.path.join(latest, 'weights', 'last.pt')
        if os.path.exists(last_pt):
            print(f"Resuming from: {last_pt}")
            model = YOLO(last_pt)
            results = model.train(resume=True)  # Resumes exactly where it crashed
            return

    # 2. Fresh training (only runs if no previous checkpoint found)
    print("Starting fresh training...")
    model = YOLO('yolov8n.pt')
    results = model.train(
        data='data.yaml',
        epochs=100,
        imgsz=1024,            # Higher resolution for small objects
        augment=True,
        workers=0,
        batch=2,               # Reduced from 4 → 2 to prevent CUDA OOM crash
        patience=20,
        device=0,
        mosaic=1.0,
        copy_paste=0.3,
        save_period=10,
        mixup=0.2,
        scale=0.9,
        cache=False,
        box=15.0,
        cls=2.0,
        overlap_mask=False     # Keep False to save RAM
    )

if __name__ == '__main__':
    train_model()