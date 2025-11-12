import cv2

def extract_frames_in_memory(video_path):
    """
    Extracts frames from a video and yields them one by one.
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise ValueError("Error opening video file")

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        yield frame

    cap.release()
