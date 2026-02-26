from ultralytics import YOLO

model = YOLO("yolov8x-seg.pt")

if __name__ == "__main__":
    results = model.predict("images/testshot.jpg", save=True, conf=0.5)
    