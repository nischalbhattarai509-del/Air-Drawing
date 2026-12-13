import cv2 #this will import open cv(cam+win+draw)
import mediapipe as mp # this will import mediapipe mp
import numpy as np #this will import numpy as nickname np

#before loop

hands = mp.solutions.hands.Hands(max_num_hands=1)
#will build the hand finder ai
draw = mp.solutions.drawing_utils #this will get a drawing tools
cam = cv2.VideoCapture(0) #this will turn on video camera
canvas = None
prev_x, prev_y = 0, 0 #there is no old point

#lets start the loop
while True: #infinite loop
    ok, frame = cam.read()#it takes one picture
    if not ok:
        break #stops the loop if it didnt work.

    frame = cv2.flip(frame, 1) #this will mirror the image
    if canvas is None: #first time only...
        canvas = np.zeros_like(frame) #make black canvas

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)#This will change bgr to rgb
    result = hands.process(rgb) #AI will search for the hand

    if result.multi_hand_landmarks: #if a hand was found.

        hand = result.multi_hand_landmarks[0]
        draw.draw_landmarks(frame, hand, mp.solutions.hands.HAND_CONNECTIONS) # Draws the hand's lines along with dots.
        h, w, _ = frame.shape #this will get picture height and width.
        tip = hand.landmark[8] # this will pick the index finger

        x = int(tip.x * w)# this will convert finger tip x into pixels.
        y = int(tip.y * h)#this will convert fingertip y into pixels.

        cv2.circle(frame, (x, y), 8, (0, 255, 0), -1) # this will put green dot in the fingertip
        if prev_x == 0 and prev_y == 0: #if there is no old point yet.
            prev_x, prev_y = x, y# this will start the old point here
        cv2.line(canvas, (prev_x, prev_y), (x, y), (0, 0, 255), 8) #old red line to new red line.
        prev_x, prev_y = x, y
    else:
        prev_x, prev_y = 0, 0 #this will forget the old point

    frame = cv2.add(frame, canvas) #put the drawing on the video
    cv2.imshow("Air Drawing", frame) # show the picture

    if cv2.waitKey(1) & 0xFF == ord("q"): # if q was pressed
        break

cam.release()
cv2.destroyAllWindows()