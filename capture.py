import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    cv2.imshow("Capture", frame)

    key = cv2.waitKey(1)

    if key == ord('s'):
        cv2.imwrite(r"C:\Users\snaya\OneDrive\Desktop\damagedetection\sample.jpg", frame)
        print("Image Saved!")

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()