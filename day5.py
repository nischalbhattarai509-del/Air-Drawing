import mediapipe as mp
import numpy as np
import cv2
import time
import math
from cvzone.HandTrackingModule import HandDetector# this will detect your hand using ai.

#lets start the camera 
camera = cv2.videoCapture
#track the hand
detector = HandDetector(detectionCon=0.8, maxHands=1)
#canvas now
canvas = None
#selected color (green)
selected_color = (0, 255, 0)
#Brush thickness
brush-thickness = 5
#object previous position dectector
prev_x, prev_y = 0, 0
#previous mode 
prev_mode = none 
#pinch state it tracks if its pinched or not 
pinch_state = False
#last tap time storing
last_tap_time = 0
#test read and flip the camera
while true:
    ret, frame = camera.read()

    if not ret:
        break

    frame = cv2.flip(frame,1)

#creating a canvas for drawing inside the loop
if canvas is None:
    canvas = np.zeros_like(frame)

    #lets detect the hand
hands, frame = detector.findHands(frame)

if hands:
    hand = hands[0]
    landmarks = hand["lmList"]
#coordinating with finger 
index_x, index_y = landmarks[8][:2]