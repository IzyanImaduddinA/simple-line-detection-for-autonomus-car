import cv2
import numpy as np

video_path = "source/road.mp4"  # Replace with your video file path
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

blue = 225
green = 225
red = 225

while True:
    ret, frame = cap.read()

    if not ret:
        break

   
    
    color  = np.uint8([[[blue,green,red]]])
    hsvColor = cv2.cvtColor(color, cv2.COLOR_BGR2HSV)
    hue = hsvColor[0][0][0]

    lower_y = np.array([hue-10,94,140])
    upper_y = np.array([hue+10,255,255])

    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask_frame = cv2.inRange(hsv_frame, lower_y, upper_y)
    edge_frame = cv2.Canny(mask_frame,74,150)
    lines = cv2.HoughLinesP(edge_frame, 1, np.pi/180, 50, maxLineGap=50)

    if lines is not None:
        for line in lines:
            x1,y1,x2,y2 = line[0]
            cv2.line(frame, (x1,y1), (x2,y2), (0,255,0), 5)

    # Display the frame (optional)
    cv2.imshow("Video Frame", frame)
    cv2.imshow("Video edge", edge_frame)

        # Wait for a key press (e.g., 'q' to quit)
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break