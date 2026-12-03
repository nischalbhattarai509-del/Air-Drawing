import cv2                             #it imports open cv
cam = cv2.VideoCapture(0)              #it opens camera
while True:                            #turn on the infinite loop
    ok, frame = cam.read()   
    if not ok:
        break  
 
    frame = cv2.flip(frame, 1)       
    cv2.imshow("Air Drawing", frame)
    if cv2.waitKey(1) == ord("q"):
        break

cam.release()                           #It release the camera
cv2.destroyAllWindows()                 #It close the window.

