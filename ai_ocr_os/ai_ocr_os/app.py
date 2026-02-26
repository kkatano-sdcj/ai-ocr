from flask import Flask, render_template, request, redirect, url_for
import os
from PIL import Image, ImageDraw
import pyocr
import pyocr.builders

app = Flask(__name__)
UPLOAD_FOLDER = "static/uploads"
PROCESSED_FOLDER = "static/processed"
TEXT_FOLDER = "static/text"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PROCESSED_FOLDER, exist_ok=True)
os.makedirs(TEXT_FOLDER, exist_ok=True)

# OCRツールの取得
tools = pyocr.get_available_tools()
if not tools:
    raise RuntimeError("OCRツールが見つかりません")
tool = tools[0]

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["file"]
        if file:
            img_path = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(img_path)
            processed_img_path, text_path, detected_text = process_image(img_path, file.filename)
            return render_template("index.html", 
                                   original_image=img_path, 
                                   processed_image=processed_img_path,
                                   detected_text=detected_text)
    return render_template("index.html")

def process_image(img_path, filename):
    img = Image.open(img_path)
    detected_text = tool.image_to_string(
        img, lang="jpn", builder=pyocr.builders.TextBuilder(tesseract_layout=6)
    )
    word_boxes = tool.image_to_string(
        img, lang="jpn", builder=pyocr.builders.WordBoxBuilder(tesseract_layout=6)
    )
    draw = ImageDraw.Draw(img)
    for word in word_boxes:
        x1, y1 = word.position[0]
        x2, y2 = word.position[1]
        draw.rectangle([x1, y1, x2, y2], outline="red", width=2)
    processed_img_path = os.path.join(PROCESSED_FOLDER, filename)
    img.save(processed_img_path)
    text_path = os.path.join(TEXT_FOLDER, filename + ".txt")
    with open(text_path, "w", encoding="utf-8") as f:
        f.write(detected_text)
    return processed_img_path, text_path, detected_text

if __name__ == "__main__":
    app.run(debug=True)
