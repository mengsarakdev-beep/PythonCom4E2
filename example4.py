import numpy as np
import cv2


def draw_circle(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.circle(blank_img, (x, y), 10, (255, 0, 0), -1)
    if event == cv2.EVENT_RBUTTONDOWN:
        cv2.circle(blank_img, (x, y), 10, (0, 255, 0), -1)


blank_img = np.ones((512, 512, 3), dtype=np.uint8)

cv2.namedWindow(winname="draw_window")

cv2.setMouseCallback("draw_window", draw_circle)

while True:

    cv2.imshow("draw_window", blank_img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cv2.destroyAllWindows()
