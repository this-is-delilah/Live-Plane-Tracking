import cv2
import numpy as np

def removeBlackBorders (img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    coords = cv2.findNonZero(gray)
    if coords is None:
        return img
    x, y, w, h = cv2.boundingRect(coords)
    return img[y:y+h, x:x+w]

video = cv2.VideoCapture(1)

while True:
    ret, frame = video.read()
    if not ret:
        break

    h, w, _ = frame.shape

    target_ratio = 3/2
    newW = w
    newH = int(w/target_ratio)

    if newH > h:
        newH = h
        newW = int(h * target_ratio)

    x1 = (w - newW) // 2
    y1 = (h - newH) // 2

    cropped = frame[y1:y1 + newH, x1:x1 + newW]

    cropped = removeBlackBorders(cropped)

    cv2.imshow("frame", cropped)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()