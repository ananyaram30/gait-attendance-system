import cv2
import os

# Set video file name
video_path = 'video.mp4'  # Replace with your file name if it's different

# Create a folder to save frames
output_dir = 'frames'
os.makedirs(output_dir, exist_ok=True)

# Open the video file
cap = cv2.VideoCapture(video_path)

frame_rate = 5  # Save every 5th frame
frame_count = 0
saved_count = 0

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    if frame_count % frame_rate == 0:
        filename = f"{output_dir}/frame_{saved_count:04d}.jpg"
        cv2.imwrite(filename, frame)
        print(f"Saved {filename}")
        saved_count += 1

    frame_count += 1

cap.release()
print("✅ All frames extracted.")
