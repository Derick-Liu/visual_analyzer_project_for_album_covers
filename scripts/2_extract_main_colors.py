import cv2
from PIL import Image
import matplotlib.pyplot as plt
import os
import numpy as np

#圖片路徑
project_dir = "/Users/nottheonlyone/Desktop/visual_analyzer_project"
image_filename = "Deca_waitasec.jpg"
image_path = os.path.join(project_dir, "images", image_filename)

#用 OpenCV 讀取圖片
cv_img = cv2.imread(image_path)

#檢查 OpenCV 是否成功讀到圖片
if cv_img is None:
    print("OpenCV 讀取失敗，請檢查圖片路徑或檔名。")
    exit()

#將 OpenCV 的 BGR 轉成 RGB
cv_img_rgb = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)

#將圖片轉成二維陣列
pixel_data = cv_img_rgb.reshape((-1, 3))

#轉成 float32，因為 kmeans 需要這種格式
pixel_data = np.float32(pixel_data)

#設定要分成幾個主色
k = 5

#設定停止條件
criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 100, 0.2)

#執行 kmeans 分群
compactness, labels, centers = cv2.kmeans(
    pixel_data,
    k,
    None,
    criteria,
    10,
    cv2.KMEANS_RANDOM_CENTERS
)

#將中心點轉回整數
centers = np.uint8(centers)

#計算每個主色出現的數量
label_counts = np.bincount(labels.flatten())

#依照出現次數由大到小排序
sorted_indices = np.argsort(label_counts)[::-1]
sorted_centers = centers[sorted_indices]
sorted_counts = label_counts[sorted_indices]

print("=== 主色分析結果 ===")
for i, color in enumerate(sorted_centers):
    print(f"主色 {i+1}: RGB = {tuple(color)}, 像素數 = {sorted_counts[i]}")

#建立主色條圖片
bar_height = 100
bar_width = 500
color_bar = np.zeros((bar_height, bar_width, 3), dtype=np.uint8)

#計算每個主色要佔多少寬度
total = np.sum(sorted_counts)
start_x = 0

for color, count in zip(sorted_centers, sorted_counts):
    end_x = start_x + int(bar_width * (count / total))
    color_bar[:, start_x:end_x, :] = color
    start_x = end_x

#顯示原圖和主色條
plt.figure(figsize=(10, 6))

plt.subplot(2, 1, 1)
plt.imshow(cv_img_rgb)
plt.title("Original Image")
plt.axis("off")

plt.subplot(2, 1, 2)
plt.imshow(color_bar)
plt.title("Main Colors")
plt.axis("off")

plt.tight_layout()
plt.show()