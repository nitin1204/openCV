import cv2
img = cv2.imread("C:\\Users\\Dell\\Pictures\\photo.jpg")
if img is not None:
    h,w,c = img.shape
    print(f"imge load \nhight:{h}\nWidth:{w}\nchannels:{c}")
else:
    print("imge not found")

