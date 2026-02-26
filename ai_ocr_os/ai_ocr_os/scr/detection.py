import os
import pyocr
import pyocr.builders
from PIL import Image, ImageDraw

# OCRツールの取得
tools  = pyocr.get_available_tools()
tool = tools[0]

# 画像の読み込み
image_path = './image/testshot2.png'
img = Image.open(image_path)

# OCRの実行
text = tool.image_to_string(
    img,
    lang="jpn",
    builder=pyocr.builders.TextBuilder(tesseract_layout=6)
    )

word_boxes = tool.image_to_string(
    img,
    lang="jpn",
    builder=pyocr.builders.WordBoxBuilder(tesseract_layout=6)
    )

# 検出結果の描画
draw = ImageDraw.Draw(img)
for box in word_boxes:
    x1, y1 = box.position[0]
    x2, y2 = box.position[1]
    draw.rectangle([x1, y1, x2, y2], outline='red', width=2)
    #draw.rectangle(list(map(int, box.position)), outline='red', width=2)
    
# 保存先フォルダの作成（存在しない場合）
os.makedirs('./detected_image', exist_ok=True)
os.makedirs('./detected_text', exist_ok=True)

# 画像の保存
output_image_path = './detected_image/detections_testshot.png'
img.save(output_image_path)
print(f'検出済み画像を保存しました！　保存先: {output_image_path}')

# テキストの保存
output_text_path = './detected_text/detections_testshot.txt'
with open(output_text_path, 'w', encoding="utf-8") as f:
    f.write(text)
print(f'検出済みテキストを保存しました！　保存先: {output_text_path}')

print(text)


