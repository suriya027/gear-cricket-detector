import cv2
import os

video_path = r"C:\Users\SURIYA\Downloads\gear\Virat Kohli s 122_ _ Super11 Asia Cup 2023 _ India vs Pakistan.mp4"
output_folder = r"C:\Users\SURIYA\Downloads\gear\cricket_dataset"
os.makedirs(output_folder, exist_ok=True)

cap = cv2.VideoCapture(video_path)
count = 0
frame_id = 0

original_fps = cap.get(cv2.CAP_PROP_FPS)
hop = round(original_fps / 5)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    if count % hop == 0:
        img_name = f"{output_folder}/sports_frame_{frame_id:04d}.jpg"
        cv2.imwrite(img_name, frame)
        frame_id += 1
    count += 1
    
cap.release()
print(f"Extracted {frame_id} frames to {output_folder}")