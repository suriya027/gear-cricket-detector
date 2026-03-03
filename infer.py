from ultralytics import YOLO
import glob
import os

# 1. Auto-detect the latest training run's best.pt
run_dirs = glob.glob(r'C:\Users\SURIYA\Downloads\gear\runs\detect\train*')
latest   = max(run_dirs, key=os.path.getmtime)   # most recently modified run
best_pt  = os.path.join(latest, 'weights', 'best.pt')
print(f"Loading model from: {best_pt}")
model = YOLO(best_pt)

# 2. Run inference on a video or image
# source='0' nu kudutha unga webcam open aagum
results = model.predict(
    source=r'C:\Users\SURIYA\Downloads\gear\Chase_master_Kohli_all_class_in_final_Aussie_innings_1080P.mp4',
    save=True,       # Results-ai save panna
    conf=0.1,
    iou=0.45,
    imgsz=1280,      # Higher resolution for better detection
    show=True,       # Video-vai live-ah paarkka
    stream=True
)
for r in results:
    pass

print("Detection complete! Results saved in runs/detect/predict folder.")