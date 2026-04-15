import cv2
import matplotlib.pyplot as plt
import os
import numpy as np

#圖片路徑
project_dir = "/Users/nottheonlyone/Desktop/visual_analyzer_project"
image_filename = "DecaJoins_UnderCurrent.jpg"
image_path = os.path.join(project_dir, "images", image_filename)

#用 OpenCV 讀取圖片
cv_img = cv2.imread(image_path)

#檢查 OpenCV 是否成功讀到圖片
if cv_img is None:
    print("OpenCV 讀取失敗，請檢查圖片路徑或檔名。")
    exit()

#將 OpenCV 的 BGR 轉成 RGB
cv_img_rgb = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)

#轉成灰階
gray_img = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)

#做二值化，讓文字和背景更容易分開
binary_img = cv2.threshold(gray_img, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]

#建立水平向的 kernel，讓相近文字連成區塊
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (25, 5))

#做膨脹，讓文字區域更容易合併
dilated = cv2.dilate(binary_img, kernel, iterations=1)

#找輪廓
contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

#複製圖片，等等拿來畫框
result_img = cv_img_rgb.copy()

#儲存通過條件的文字區域
text_regions = []

#逐一檢查每個輪廓
for contour in contours:
    x, y, w, h = cv2.boundingRect(contour)

    #過濾太小的區域
    if w < 30 or h < 10:
        continue

    #過濾太高太窄、不像文字行的區域
    aspect_ratio = w / h
    if aspect_ratio < 1.5:
        continue

    #保留可能是文字的區域
    text_regions.append((x, y, w, h))

#依照 y 座標排序，讓輸出順序比較自然
text_regions = sorted(text_regions, key=lambda region: region[1])

print("=== 文字區域分析結果 ===")

if len(text_regions) == 0:
    print("沒有偵測到明顯文字區域。")
else:
    print(f"偵測到 {len(text_regions)} 個可能的文字區域：")

    for i, (x, y, w, h) in enumerate(text_regions):
        print(f"文字區域 {i+1}: x={x}, y={y}, w={w}, h={h}")

        #在圖上畫框
        cv2.rectangle(result_img, (x, y), (x + w, y + h), (255, 0, 0), 2)

        #加上編號
        cv2.putText(
            result_img,
            f"{i+1}",
            (x, y - 5),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 0, 0),
            2
        )

#顯示結果
plt.figure(figsize=(10, 8))

plt.subplot(2, 1, 1)
plt.imshow(result_img)
plt.title("Detected Text Regions")
plt.axis("off")

plt.subplot(2, 1, 2)
plt.imshow(dilated, cmap="gray")
plt.title("Processed Binary Image")
plt.axis("off")

plt.tight_layout()
plt.show()