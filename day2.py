hands = mp.solutions.hands.Hands(max_num_hands = 1) #Make hand finder.

rgb = cv2.cvtColor(Frame, cv2.COLOR_BGR2RGB) #Helps to convert the bgr color into the rgb.

result = hands.process(rgb) #Ask the AI

if result.multi_hand_landmarks: #(did ai found a hand)
    hand = result.multi_hand_landmarks[0]   #If hand was found.
    
    draw.draw_landmarks(frame, hand, mp.solutions.hands.HANDS_CONNECTIONS) #Draw it

