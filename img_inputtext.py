import cv2 

img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg")
if img is None:
    print("img is not working")
else:
    print("img is load sucessfullay ")
    text = "my photo"
    org = (10,150)
    font = cv2.FONT_HERSHEY_SIMPLEX
    fontsacle = 1.2
    color = (0,200,0)
    thickness = 3
    img_inputtext = cv2.putText(img,text,org,font,fontsacle,color,thickness)
    cv2.imshow("img input text",img_inputtext)
    cv2.waitKey(0)
    cv2.destroyAllWindows
