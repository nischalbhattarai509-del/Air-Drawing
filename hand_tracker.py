import cv
cam = cv2.videocapture(0)

while true:
    ok, frame = cam.read()
    if not ok:
        break

    cv2.imshow("Air Drawing", frame) #this will show the picture in the window

    if cv2.waitKey(1) & 0xFF == ord("q"):#wait 1 milli sec, check if "q" was pressed
        break
    cam release()
    cv2 distroyAllWindows() #close the window