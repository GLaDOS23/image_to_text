import easyocr
import cv2
import os
import sys

MODEL_DIR = r"\model"
IMAGE_PATH = r"\1.jpg"

if not os.path.exists(IMAGE_PATH):
    print(f"файл не найден")
    sys.exit(1)

img = cv2.imread(IMAGE_PATH)
if img is None:
    try:
        from PIL import Image
        import numpy as np
        pil_img = Image.open(IMAGE_PATH).convert('RGB')
        img = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
    except Exception as e:
        print(f"не удалось загрузить изображение")
        sys.exit(1)

reader = easyocr.Reader(
    ['ru'],
    gpu=False,
    download_enabled=False,
    model_storage_directory=MODEL_DIR,
    verbose=False
)

results = reader.readtext(img, detail=0)

if not results:
    print("Текст не найден")
else:
    for line in results:
        print(line)
    with open("result.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(results))
