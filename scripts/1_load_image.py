import cv2
from PIL import Image
import matplotlib.pyplot as plt
import os

#圖片路徑
# image_path = os.path.join("visual_analyzer_project","images", "DecaJoins_UnderCurrent.jpg")
project_dir = "/Users/nottheonlyone/Desktop/visual_analyzer_project"
image_filename = "DecaJoins_UnderCurrent.jpg"
image_path = os.path.join(project_dir, "images", image_filename)

#用 Pillow 讀取圖片
pil_img = Image.open(image_path)

print("=== Pillow 讀取結果 ===")
print("圖片大小（寬, 高）:", pil_img.size)
print("圖片模式:", pil_img.mode)

#用 OpenCV 讀取圖片
cv_img = cv2.imread(image_path)

#檢查 OpenCV 是否成功讀到圖片
if cv_img is None:
    print("OpenCV 讀取失敗，請檢查圖片路徑或檔名。")
    exit()

print("\n=== OpenCV 讀取結果 ===")
print("圖片形狀（高, 寬, 通道）:", cv_img.shape)

#將 OpenCV 的 BGR 轉成 RGB
cv_img_rgb = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)

#顯示圖片
plt.figure(figsize=(8, 4)) #視窗大小(寬,高)
plt.imshow(cv_img_rgb)
plt.title("Loaded Image with OpenCV")
plt.axis("off")
plt.show()