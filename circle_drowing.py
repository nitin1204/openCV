import cv2 
img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg")
if img is None:
    print("img is not working")
else:
    print("img is load sucessfullay ")
    # (h,w) = img.shape[:2]
    # center = (h//2,w//2)
    center = (117,115)
    radius = 17
    color = (90,100,80)
    thickness = 3
    img_circle = cv2.circle(img,center,radius,color,thickness)
    cv2.imshow("img circle",img)
    cv2.waitKey(0)
    cv2.destroyAllWindows
