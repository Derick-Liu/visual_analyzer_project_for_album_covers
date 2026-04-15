import cv2
from PIL import Image
import matplotlib.pyplot as plt
import os
import numpy as np

#圖片路徑
project_dir = "/Users/nottheonlyone/Desktop/visual_analyzer_project"
image_filename = "mijinshanshu.jpg"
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

#將 RGB 轉成 HSV
hsv_img = cv2.cvtColor(cv_img_rgb, cv2.COLOR_RGB2HSV)

gray_img = cv2.cvtColor(cv_img_rgb, cv2.COLOR_RGB2GRAY)

#取出飽和度 S 和亮度 V
h_channel = hsv_img[:, :, 0]
s_channel = hsv_img[:, :, 1] #[x,y,rgb]
v_channel = hsv_img[:, :, 2]

#只保留有明顯彩度的像素
color_mask = s_channel > 40
valid_hues = h_channel[color_mask]

#計算暖色與冷色像素數量
warm_count = np.sum((valid_hues <= 25) | ((valid_hues >= 160) & (valid_hues <= 179)))
cool_count = np.sum((valid_hues >= 90) & (valid_hues <= 140))

#判斷冷暖色傾向
total_color_pixels = len(valid_hues)

if total_color_pixels == 0:
    color_temperature = "無明顯冷暖傾向"
else:
    warm_ratio = warm_count / total_color_pixels
    cool_ratio = cool_count / total_color_pixels

    if warm_ratio > cool_ratio + 0.1:
        color_temperature = "偏暖色"
    elif cool_ratio > warm_ratio + 0.1:
        color_temperature = "偏冷色"
    else:
        color_temperature = "冷暖平衡"

#計算平均飽和度和平均亮度
mean_saturation = np.mean(s_channel)
mean_brightness = np.mean(v_channel)

#計算彩度對比分數（飽和度標準差）
saturation_contrast_score = np.std(s_channel)
#計算明暗對比度分數（灰階標準差）
brightness_contrast_score = np.std(gray_img)

#計算明暗對比度分數（百分位差）
p10 = np.percentile(gray_img, 5)
p90 = np.percentile(gray_img, 95)
brightness_contrast_range = p90 - p10

print("=== 圖片整體分析結果 ===")
print(image_filename)
print("平均亮度:", round(mean_brightness, 2))
print("平均飽和度:", round(mean_saturation, 2))
print("彩度對比分數:", round(saturation_contrast_score, 2))
print("明暗對比度分數（標準差）:", round(brightness_contrast_score, 2))
print("明暗對比度分數（p95-p5）:", round(brightness_contrast_range, 2))
print("暖色像素數:", warm_count)
print("冷色像素數:", cool_count)

#根據亮度做簡單判斷
if mean_brightness < 85:
    brightness_text = "這張圖整體偏暗"
elif mean_brightness < 170:
    brightness_text = "這張圖整體亮度中等"
else:
    brightness_text = "這張圖整體偏亮"

#根據整體彩度做簡單判斷
if mean_saturation < 85:
    saturation_level = "低"
    saturation_text = "這張圖整體彩度偏低"
elif mean_saturation < 170:
    saturation_level = "中"
    saturation_text = "這張圖整體彩度中等"
else:
    saturation_level = "高"
    saturation_text = "這張圖整體彩度偏高"

#根據彩度對比分數做簡單判斷
if saturation_contrast_score < 40:
    saturation_contrast_level = "低"
elif saturation_contrast_score < 80:
    saturation_contrast_level = "中"
else:
    saturation_contrast_level = "高"

# #根據明暗對比度分數做簡單判斷(灰階標準差)
# if brightness_contrast_score < 30:
#     brightness_contrast_level = "低"
# elif brightness_contrast_score < 55:
#     brightness_contrast_level = "中"
# else:
#     brightness_contrast_level = "高"

#根據明暗對比度分數做簡單判斷（百分位差）
if brightness_contrast_range < 60:
    brightness_contrast_level = "低"
elif brightness_contrast_range <= 140:
    brightness_contrast_level = "中"
else:
    brightness_contrast_level = "高"

print(brightness_text)
print(saturation_text)
print("整體彩度等級:", saturation_level)
print("彩度對比等級:", saturation_contrast_level)
print("明暗對比度等級:", brightness_contrast_level)
print("冷暖色傾向:", color_temperature)


#顯示原圖
plt.figure(figsize=(8, 4))
plt.imshow(cv_img_rgb)
plt.title("Original Image")
plt.axis("off")
plt.show()