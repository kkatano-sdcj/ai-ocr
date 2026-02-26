import json
from ultralytics import YOLO

# トレーニングデータセットの準備
dataset_config = """
path: ./datasets/
train: images/train
val: images/val
test: images/test

names:
    0: checkmark
"""


def train_detector(train_data):
    # モデルの設定・読み込み
    model = YOLO('yolo8n.pt')
    # 学習
    model.train(
        data=train_data, 
        epochs=100, 
        batch=16, 
        imgsz=640, 
        weights="yolov8n.pt", 
        project="runs/train", 
        name="checkmark_detector"
        )
    # モデルのエクスポート
    model.export(format="torchscript")
    
train_detector(dataset_config)