import cv2
img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg",cv2.IMREAD_GRAYSCALE)
ret,thresh_img = cv2.threshold(img,200,400,cv2.THRESH_BINARY)


cv2.imshow("original img",img)
cv2.imshow("threshold img ",thresh_img)
cv2.waitKey(0)
cv2.destroyAllWindows()