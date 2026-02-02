import cv2
cap = cv2.VideoCapture(0)
while True:
    ret,frame = cap.read()
    if not ret:
        print("not a read frame")
        break
    cv2.imshow("webcam frame",frame)
    if cv2.waitKey(1) & 0xff == ord("0"):
        print("exiting....")
        break
cap.release()
cv2.destroyAllWindows()
