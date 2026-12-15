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
#test read and flip the camera
while True:
    ret, frame = camera.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)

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

        if fingers[1] == 1 and fingers[2] == 0:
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
        prev_mode = mode

#calculating fingers distace
        distance = math.hypot(
            index_x - thumb_x,
            index_y -thumb_y
        )
        if distance < 30:
            pinch = True 
        else:
            pinch = False 
        print(mode, distance, pinch)

    
    mask = np.any(canvas !=0, axis=2)
    frame[mask] = canvas[mask]
    cv2.imshow("Air Drawing", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()

