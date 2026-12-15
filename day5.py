import mediapipe as mp
import numpy as np
import cv2
import time
import math
from cvzone.HandTrackingModule import HandDetector #this will detect your hand using ai.#

#lets start the camera 
camera = cv2.VideoCapture(0)
#track the hand
detector = HandDetector(detectionCon=0.8, maxHands=1)
#canvas now and creating variables
canvas = None
#selected color (green)
selected_color = (0, 255, 0)
#Brush thickness
brush_thickness = 5
#object previous position dectector
prev_x, prev_y = 0, 0
#previous mode 
prev_mode = None 
#pinch state it tracks if its pinched or not 
pinch_state = False
#last tap time storing
last_tap_time = 0
last_section = None

# Available colors
colors = [
    (0, 0, 255),    # Red
    (0, 255, 0),    # Green
    (255, 0, 0),    # Blue
    (0, 255, 255)   # Yellow
]

# Toolbar height
toolbar_height = 70

#test read and flip the camera
while True:
    ret, frame = camera.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)

    h, w, _ = frame.shape
    box_width = w // 5

#creating a canvas for drawing inside the loop
    if canvas is None:
        canvas = np.zeros_like(frame)

    #lets detect the hand
    hands, frame = detector.findHands(frame)
    mode = 'Idle'

    if hands:
        hand = hands[0]
        landmarks = hand["lmList"]
#coordinating with finger lr and u
        index_x, index_y = landmarks[8][:2]
        thumb_x, thumb_y = landmarks[4][:2]
#checking whether the finger is raised or not 
        fingers = detector.fingersUp(hand)

        distance = math.hypot(
            index_x - thumb_x,
            index_y - thumb_y
        )

        if distance < 30:
            pinch = True
        else:
            pinch = False

        clicked = pinch and not pinch_state
        pinch_state = pinch

        if 0 <= index_y < toolbar_height and 0 <= index_x < w:
            mode = "Select"
            prev_x, prev_y = 0, 0

            section = min(4, index_x // box_width)

                        # Color selection
            if section < 4:
                selected_color = colors[section]

            # Brush thickness control
            elif section == 4:

                mode = "Resize"

                brush_thickness = int(
                    np.interp(distance, [20, 200], [2, 40])
                )

        elif fingers[1] == 1 and fingers[2] == 0:
            mode = "Draw"

            if prev_mode != mode:
                prev_x, prev_y = index_x, index_y

            cv2.line(
                canvas,
                (prev_x, prev_y),
                (index_x, index_y),
                selected_color,
                brush_thickness
            )

            prev_x, prev_y = index_x, index_y

        elif fingers[1] == 1 and fingers[2] == 1:
            mode = "Erase"

            if prev_mode != mode:
                prev_x, prev_y = index_x, index_y

            cv2.line(
                canvas,
                (prev_x, prev_y),
                (index_x, index_y),
                (0, 0, 0),
                30
            )

            prev_x, prev_y = index_x, index_y

        else:
            mode = "Idle"
            prev_x, prev_y = 0, 0

    # Reset previous position when idle
    if mode == "Idle":
        prev_x, prev_y = 0, 0

    # Reset double pinch when leaving color boxes
    if mode != "Select":
        last_tap_time = 0
        last_section = None

    # Reset pinch when hand disappears
    if not hands:
        pinch_state = False

    prev_mode = mode

    # Combine drawing and camera
    mask = np.any(canvas != 0, axis=2)
    frame[mask] = canvas[mask]

    # Create four color boxes
    for i in range(4):
        start_x = i * box_width
        end_x = (i + 1) * box_width - 1

        cv2.rectangle(
            frame,
            (start_x, 0),
            (end_x, toolbar_height - 1),
            colors[i],
            -1
        )


    # Create brush thickness box
    cv2.rectangle(
        frame,
        (4 * box_width, 0),
        (w - 1, toolbar_height - 1),
        (60, 60, 60),
        -1
    )

    # Display brush thickness
    cv2.putText(
        frame,
        f"SIZE: {brush_thickness}",
        (4 * box_width + 10, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    if hands:
        cv2.circle(
            frame,
            (index_x, index_y),
            8,
            (255, 255, 255),
            2
        )

    cv2.imshow("Air Drawing", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()

