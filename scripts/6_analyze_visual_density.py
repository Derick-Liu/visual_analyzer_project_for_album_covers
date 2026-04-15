import cv2
import matplotlib.pyplot as plt
import os
import numpy as np

#圖片路徑
project_dir = "/Users/nottheonlyone/Desktop/visual_analyzer_project"
image_filename = "amazingshow.jpg"
image_path = os.path.join(project_dir, "images", image_filename)
# DecaJoins_UnderCurrent, ESO, Taylor, oldwang.png, queen-ii-by-queen, queen2, Unknown Pleasures’ Joy Division, mijinshanshu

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

#做高斯模糊，降低細碎雜訊影響
blurred_gray = cv2.GaussianBlur(gray_img, (7, 7), 0)

#做 Laplacian，取得明暗變化強度
laplacian = cv2.Laplacian(blurred_gray, cv2.CV_64F)
contrast_map = np.absolute(laplacian)
contrast_map = np.uint8(contrast_map)

#設定高變化區域門檻
threshold_value = 6

#建立高密度區域遮罩
density_mask = contrast_map > threshold_value

#計算視覺密度分數（高變化區域比例）
visual_density_score = np.sum(density_mask) / density_mask.size

#根據視覺密度分數做簡單判斷
if visual_density_score < 0.10:
    visual_density_level = "低"
elif visual_density_score < 0.25:
    visual_density_level = "中"
else:
    visual_density_level = "高"

print("=== 視覺密度分析結果 ===")
print("視覺密度分數:", round(visual_density_score, 4))
print("視覺密度等級:", visual_density_level)

#做可視化遮罩圖
density_mask_img = np.zeros_like(cv_img_rgb)
density_mask_img[density_mask] = [255, 0, 0]

overlay_img = cv_img_rgb.copy()
overlay_img[density_mask] = [255, 0, 0]

#顯示結果
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.imshow(cv_img_rgb)
plt.title("Original Image")
plt.axis("off")

plt.subplot(3, 1, 2)
plt.imshow(contrast_map, cmap="gray")
plt.title("Blurred Laplacian Contrast Map")
plt.axis("off")

plt.subplot(3, 1, 3)
plt.imshow(overlay_img)
plt.title("Visual Density Overlay")
plt.axis("off")

plt.tight_layout()
plt.show()