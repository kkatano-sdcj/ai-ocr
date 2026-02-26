import os
import Levenshtein

# テキストファイルの読み込み
def load_text(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read().strip()
        return text
    
# WERの計算
def calculate_wer(ref, hyp):
     """単語誤り率（WER: Word Error Rate）を計算"""
     ref_words = ref.split()
     hyp_words = hyp.split()
     return Levenshtein.distance("".join(ref_words), "".join(hyp_words)) / max(1, len(ref_words))

# CERの計算
def calculate_cer(ref, hyp):
    """文字誤り率（CER: Character Error Rate）を計算"""
    return Levenshtein.distance(ref, hyp) / max(1, len(ref))

# OCRの精度を評価する
def evaluiate_ocr():
    """OCRの精度を評価する"""
    text_folder = './text'
    detections_text_folder = './detected_text'

    ref_file = os.path.join(text_folder, 'test.txt')
    hyp_file = os.path.join(detections_text_folder, 'detections_testshot.txt')

    if not os.path.exists(ref_file) or not os.path.exists(hyp_file):
        print(f'評価用のファイルが存在しません: ')
        return
    
    ref_text = load_text(ref_file)
    hyp_text = load_text(hyp_file)

    wer = calculate_wer(ref_text, hyp_text)
    cer = calculate_cer(ref_text, hyp_text)

    print(f"WER (単語誤り率): {wer:.4f}")
    print(f"CER (文字誤り率): {cer:.4f}")


if __name__ == '__main__':
    evaluiate_ocr()
