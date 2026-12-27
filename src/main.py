
import cv2

# Kết nối với webcam mặc định
camera = cv2.VideoCapture(0)

cv2.namedWindow("Eye Tracking", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Eye Tracking", 1280, 720)

while True:
    # Đọc một frame từ webcam
    success, frame = camera.read()

    if not success:
        print("Cannot read frame")
        break

    # Hiển thị hình ảnh
    cv2.imshow("Eye Tracking", frame)

    # Nhấn Q để thoát
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Giải phóng webcam
camera.release()
cv2.destroyAllWindows()
