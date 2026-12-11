import cv2
import mediapipe as mp

hands = mp.solutions.hands.Hands(max_num_hands = 1)
draw = mp.solutions.drawing_utils

cam = cv2.VideoCapture(0)

while True: #this will start the infinite loop
    ok, frame = cam.read() 
    if not ok: #if taking pictures fails 
        break #this will stops the loop
    frame = cv2.flip(frame, 1)#Mirror the picture and 1 = left to right

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB) #change colors BGR-RGB
    result = hands.process(rgb) #Ai will look for the hand in the picture

    if result.multi_hand_landmarks: #if the ai found a hand 
        hand = result.multi_hand_landmarks[0] # this will take the first hand 
        draw.draw_landmarks(frame, hand, mp.solutions.hands.HAND_CONNECTIONS) #THIS will draw the dots and the line on all over the hand.
        print(hand.landmark[8].x, hand.landmark[8].y)#print where the index finger is 

        h, w, _ = frame.shape #1. get picture height and weidth
        tip = hand.landmark[8] #pick point 8 = index finger
        x = int(tip.x *w) #make x need w from line 1
        y = int(tip.y * h)# make y need h from the line 1
        cv2.circle(frame, (x, y), 6, (0, 225, 0), -1) #DRAWS thew dot need x and y 


    cv2.imshow("Air Drawing", frame) 
    if cv2.waitKey(1) & 0xFF == ord("q"): #wait for 1 min and if "q" is pressed this will stop the loop
        break

cam.release()
cv2.destroyAllWindows()