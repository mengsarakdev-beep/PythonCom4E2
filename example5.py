import numpy as np
import cv2

ix = -1
iy = -1
drawing = False


def draw_rect(event, x, y, flags, param):
    global ix, iy, drawing
    if event == cv2.EVENT_LBUTTONDOWN:
        ix = x
        iy = y
        drawing = True
    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            cv2.rectangle(blank_img, (ix, iy), (x, y), (255, 0, 0), 1)
    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        cv2.rectangle(blank_img, (ix, iy), (x, y), (255, 0, 0), 1)


blank_img = np.ones((512, 512, 3), dtype=np.uint8)
cv2.namedWindow(winname="draw_window")
cv2.setMouseCallback("draw_window", draw_rect)
while True:
    cv2.imshow("draw_window", blank_img)
    if cv2.waitKey(1) & 0xFF == 27:
        break
cv2.destroyAllWindows()
