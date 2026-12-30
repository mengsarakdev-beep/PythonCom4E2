import cv2

# Read the image from the images folder
img = cv2.imread('./parrot.jpg')

# Display the image
cv2.imshow('Parrot', img)

# Keep the image window open
while True:
    cv2.imshow("Parrot", img)

    # Press ESC to close the window
    if cv2.waitKey(1) & 0xFF == 27:
        break

# Close all OpenCV windows
cv2.destroyAllWindows()