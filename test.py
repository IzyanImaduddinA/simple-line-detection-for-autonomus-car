import cv2
import numpy as np

video_path = "source/road.mp4"  # Replace with your video file path
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

def make_coordinat(frame, line_parameter):
    slope, intercet = line_parameter
    y1 = frame.shape[0]
    y2 = int(y1*(3/5))
    x1 = int((y1-intercet)/slope)
    x2 = int((y2-intercet)/slope)
    return np.array([x1,y1,x2,y2])

def avarage_slope_interception(frame, lines):
    left_fit = []
    right_fit = []
    for line in lines:
        x1,y1,x2,y2 = line.reshape(4)
        parameters = np.polyfit((x1,x2),(y1,y2),1)
        slope = parameters[0]
        intercept = parameters[1]
        if slope < 0:
            left_fit.append((slope, intercept))
        else:
            right_fit.append((slope, intercept))
    left_fit_avarage = np.average(left_fit, axis=0)
    right_fit_avarage = np.average(right_fit, axis=0)
    left_line = make_coordinat(frame, left_fit_avarage)
    right_line = make_coordinat(frame, right_fit_avarage)
    return np.array([left_line, right_line])

def canny(frame):
    grayscale_frame = cv2.cvtColor(frame,cv2.COLOR_RGB2GRAY)
    blur_frame = cv2.GaussianBlur(grayscale_frame, (5, 5), 0)
    canny_frame = cv2.Canny(blur_frame, 50, 150)
    return canny_frame

def display_lanes(frame, lines):
    line_frame = np.zeros_like(frame)
    if lines is not None:
        for x1,y1,x2,y2 in lines:
            cv2.line(line_frame, (x1,y1), (x2,y2), (255,0,0), 10)
    return line_frame
    
def region_of_interest(frame):
    height = frame.shape[0]
    polygons = np.array([
        [(200, height), (1100,height), (550,250)]
        ])
    mask = np.zeros_like(frame)
    cv2.fillPoly(mask, polygons, 255)
    masked_frame = cv2.bitwise_and(frame, mask)
    return masked_frame

# image = cv2.imread("source/test_image.jpg")
# lane_image = np.copy(image)
# canny_image = canny(lane_image)
# cropped_image = region_of_interest(canny_image)
# lines = cv2.HoughLinesP(cropped_image, 2, np.pi/180, 100, np.array([]), minLineLength=40, maxLineGap=5)
# avaraged_lines =  avarage_slope_interception(lane_image, lines)
# line_image = display_lanes(image, avaraged_lines)
# combo_image = cv2.addWeighted(lane_image, 0.8, line_image, 1, 1)

# cv2.imshow("result", combo_image)
# cv2.waitKey(0)

while True:
    ret, frame = cap.read()
    
    lane_image = np.copy(frame)
    canny_image = canny(lane_image)
    cropped_image = region_of_interest(canny_image)
    lines = cv2.HoughLinesP(cropped_image, 2, np.pi/180, 100, np.array([]), minLineLength=40, maxLineGap=5)
    avaraged_lines =  avarage_slope_interception(lane_image, lines)
    line_image = display_lanes(frame, avaraged_lines)
    combo_image = cv2.addWeighted(lane_image, 0.8, line_image, 1, 1)
    cv2.imshow("Video Frame", combo_image)

        # Wait for a key press (e.g., 'q' to quit)
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break