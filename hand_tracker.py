import cv2
import mediapipe as mp

hands = mp.solutions.hands.Hands(max_num_hands = 1) #Make hand finder.
draw = mp.solutions.drawing_utils


cam = cv2.VideoCapture(0)

while True:
    ok, frame = cam.read()
    
    if not ok:
        break
    frame = cv2.flip(frame, 1)#mirror the picture (1 = left-right)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB) #Helps to convert the bgr color into the rgb.
    result = hands.process(rgb) #Ask the AI



    if result.multi_hand_landmarks: #(did ai found a hand)
        hand = result.multi_hand_landmarks[0]   #If hand was found.
        draw.draw_landmarks(frame, hand, mp.solutions.hands.HAND_CONNECTIONS) #Draw it



    cv2.imshow("Air Drawing", frame) #this will show the picture in the window

    if cv2.waitKey(1) & 0xFF == ord("q"):#wait 1 milli sec, check if "q" was pressed
        break
    
cam.release()
cv2.destroyAllWindows() #close the windows






