import cv2
import mediapipe as mp
import os
import json

# Input and output directories
input_folder = 'frames'        # From Part 1
output_folder = 'keypoints'    # To save skeleton data
os.makedirs(output_folder, exist_ok=True)

# Initialize MediaPipe pose model
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(static_image_mode=True)
mp_drawing = mp.solutions.drawing_utils

# Loop through each image in the 'frames' folder
for filename in sorted(os.listdir(input_folder)):
    if filename.endswith('.jpg'):
        image_path = os.path.join(input_folder, filename)
        image = cv2.imread(image_path)
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        results = pose.process(image_rgb)

        if results.pose_landmarks:
            keypoints = {}
            for i, lm in enumerate(results.pose_landmarks.landmark):
                keypoints[f"landmark_{i}"] = {
                    'x': lm.x,
                    'y': lm.y,
                    'z': lm.z,
                    'visibility': lm.visibility
                }

            # Save keypoints as JSON
            json_path = os.path.join(output_folder, filename.replace('.jpg', '.json'))
            with open(json_path, 'w') as f:
                json.dump(keypoints, f, indent=2)

            print(f"Saved keypoints for {filename}")
        else:
            print(f"No pose detected in {filename}")

print("✅ Pose estimation completed.")
