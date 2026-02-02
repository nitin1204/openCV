import cv2 
img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg")
if img is None:
    print("img is not working")
else:
    print("img is load sucessfullay ")
    pt1 = (30,50)
    pt2 = (120,150)
    color = (90,100,80)
    thickness = 3
    img_rectangle = cv2.rectangle(img,pt1,pt2,color,thickness)
    cv2.imshow("ractangle drowing",img_rectangle)
    cv2.waitKey(0)
    cv2.destroyAllWindows
