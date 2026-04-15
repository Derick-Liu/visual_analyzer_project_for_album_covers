#4第一名
#用cv2.Laplacian對比度偵測視覺焦點
#原本沒模糊，雜點會導致失準
#如果視覺焦點不是靠明暗對比形成的，則無效。例如蒙太奇、微觀視角、平均分散（本來就無視覺焦點）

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

#轉成灰階，模糊
gray_img = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)
blurred_gray = cv2.GaussianBlur(gray_img, (41, 41), 0)

#做明暗對比分析
laplacian = cv2.Laplacian(blurred_gray, cv2.CV_64F)
contrast_map = np.absolute(laplacian)
contrast_map = np.uint8(contrast_map)

#取得圖片尺寸
height, width = contrast_map.shape

#計算每一格的高度與寬度
cell_height = height // 3
cell_width = width // 3

#建立 3x3 邊緣量矩陣
grid_scores = np.zeros((3, 3), dtype=np.int32)

#逐格計算邊緣量
for row in range(3):
    for col in range(3):
        y1 = row * cell_height
        y2 = (row + 1) * cell_height if row < 2 else height

        x1 = col * cell_width
        x2 = (col + 1) * cell_width if col < 2 else width

        cell = contrast_map[y1:y2, x1:x2]
        grid_scores[row, col] = np.sum(cell)

print("=== 3x3 構圖分析結果 ===")
print(grid_scores)

#找出邊緣量最多的區域
max_index = np.unravel_index(np.argmax(grid_scores), grid_scores.shape)
max_row, max_col = max_index

position_names = [
    ["左上", "上中", "右上"],
    ["左中", "中央", "右中"],
    ["左下", "下中", "右下"]
]

main_position = position_names[max_row][max_col]
print("視覺重心最強區域：", main_position)

#做簡單文字判斷
if max_col == 0:
    horizontal_text = "畫面重心偏左"
elif max_col == 1:
    horizontal_text = "畫面重心偏中間"
else:
    horizontal_text = "畫面重心偏右"

if max_row == 0:
    vertical_text = "畫面重心偏上"
elif max_row == 1:
    vertical_text = "畫面重心偏中間"
else:
    vertical_text = "畫面重心偏下"

print(horizontal_text)
print(vertical_text)

#在原圖上畫出 3x3 格線
grid_img = cv_img_rgb.copy()

for i in range(1, 3):
    x = i * cell_width
    y = i * cell_height

    cv2.line(grid_img, (x, 0), (x, height), (255, 0, 0), 2)
    cv2.line(grid_img, (0, y), (width, y), (255, 0, 0), 2)

#標記視覺重心最強區域中心點
center_x = max_col * cell_width + cell_width // 2
center_y = max_row * cell_height + cell_height // 2
cv2.circle(grid_img, (center_x, center_y), 20, (255, 0, 0), -1)

#顯示原圖格線版和邊緣圖
plt.figure(figsize=(10, 8))

plt.subplot(2, 1, 1)
plt.imshow(grid_img)
plt.title("Composition Grid Analysis")
plt.axis("off")

plt.subplot(2, 1, 2)
plt.imshow(contrast_map, cmap="gray")
plt.title("Contrast Map")
plt.axis("off")

plt.tight_layout()
plt.show()