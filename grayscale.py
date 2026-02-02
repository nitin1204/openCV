import cv2
# img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg")

# if img is not None:
#     gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
#     cv2.imshow("img graysclar",gray)
#     cv2.waitKey(0)
#     cv2.destroyAllWindows()
# else:
#     print("img not found")
img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg")
if img is not None:
    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    cv2.imshow("img gray sclar",gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    success = cv2.imwrite("graysclar.jpg",gray)
    if success:
        print("img save sucessfully in graysclar.jpg")
    else:
        print("img not save ")
else:
    print("imf not found")