from ultralytics import YOLO

# モデルの読み込み
model = YOLO("yolov8n.pt")

if __name__ == "__main__":
    # 推論
    results = model.predict("./images/testimage1.png", save=True, conf=0.5)
