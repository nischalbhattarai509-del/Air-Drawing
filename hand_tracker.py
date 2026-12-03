import cv2
cam = cv2.VideoCapture(0)

while True:
    ok, frame = cam.read()
    
    if not ok:
        break
    frame = cv2.flip(frame, 1)#mirror the picture (1 = left-right)

    cv2.imshow("Air Drawing", frame) #this will show the picture in the window

    if cv2.waitKey(1) & 0xFF == ord("q"):#wait 1 milli sec, check if "q" was pressed
        break
    
cam.release()
cv2.destroyAllWindows() #close the windows

