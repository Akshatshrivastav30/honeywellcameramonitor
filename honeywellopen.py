import cv2

# The URL-encoded RTSP path for your Honeywell Impact camera
# %40 is used to represent the '@' in your password: Adverto@123
rtsp_url = "rtsp://admin:Adverto%40123@192.168.1.2:554/cam/realmonitor?channel=1&subtype=0"

def open_camera():
    # Initialize the video capture
    cap = cv2.VideoCapture(rtsp_url)

    # Check if the camera opened successfully
    if not cap.isOpened():
        print("Error: Could not open the RTSP stream. Check if port 554 is open.")
        return

    print("Successfully connected to the camera. Press 'q' to exit.")

    while True:
        # Capture frame-by-frame
        ret, frame = cap.read()

        if not ret:
            print("Error: Failed to receive frame. The stream might have dropped.")
            break

        # Display the resulting frame
        cv2.imshow('Honeywell Impact Live Feed', frame)

        # Break the loop on 'q' key press
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release everything when done
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    open_camera()