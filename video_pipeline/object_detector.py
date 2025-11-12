from ultralytics import YOLO

# Load a pre-trained YOLO model
model = YOLO("yolov8n.pt")

def detect_objects(image_path):
    """
    Performs object detection on an image and returns a list of detected objects.
    """
    results = model(image_path)
    detected_objects = []
    for result in results:
        for box in result.boxes:
            detected_objects.append({
                "label": model.names[int(box.cls)],
                "confidence": float(box.conf),
                "box": [int(coord) for coord in box.xyxy[0]]
            })
    return detected_objects
