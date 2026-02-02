import cv2
import numpy as np
img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg")
sharpen_kernal = np.array([
    [0,-1,0],
    [-1,5,-1],
    [0,-1,0]
])
sharpened = cv2.filter2D(img,-1,sharpen_kernal)
cv2.imshow("original img",img)
cv2.imshow("sharpened img ",sharpened)
cv2.waitKey(0)
cv2.destroyAllWindows()