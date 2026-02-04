import cv2


pipeline = (
    "rtspsrc location=rtsp://admin:Adverto%40123@192.168.1.2:554/cam/realmonitor?channel=1&subtype=0 latency=0 ! "
    "rtph265depay ! "
    "h265parse ! "
    "avdec_h265 ! "
    "videoconvert ! "
    "video/x-raw, format=BGR ! "
    "appsink drop=1"
)

def open_camera_gstreamer():
    
    cap = cv2.VideoCapture(pipeline, cv2.CAP_GSTREAMER)

    if not cap.isOpened():
        print("Error: GStreamer pipeline failed. Ensure GStreamer is installed.")
        return

    print("GStreamer Pipeline Active. Press 'q' to exit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            continue # Helps skip the 'POC' error frames

        cv2.imshow('Honeywell GStreamer Feed', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    open_camera_gstreamer()