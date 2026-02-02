import cv2
img  = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg")
(h,w) = img.shape[:2]
center = (h//2,w//2)
m = cv2.getRotationMatrix2D(center,60,1.0)
rotation = cv2.warpAffine(img,m,(w,h))
cv2.imshow("original img",img)
cv2.imshow("rotation img ",rotation)
cv2.waitKey(0)
cv2.destroyAllWindows