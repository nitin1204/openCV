import cv2
cap = cv2.VideoCapture(0)
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_hight = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

codec = cv2.VideoWriter_fourcc(*'XVID')
recoreded = cv2.VideoWriter("my_video.mp4",codec,20,(frame_width,frame_hight))
while True:
    success,image = cap.read()
    if not success:
        break
    recoreded.write(image)
    cv2.imshow("Video Recording live",image)
    if cv2.waitKey(1)& 0xff == ord('0'):
        print("exting")
cap.release()
recoreded.release()
cv2.destroyAllWindows()