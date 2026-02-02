import cv2
img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg",cv2.IMREAD_GRAYSCALE)
edges = cv2.Canny(img,100,200)
cv2.imshow("original img",img)
cv2.imshow("canny edges ",edges)
cv2.waitKey(0)
cv2.destroyAllWindows()