from ultralytics import YOLO
import cv2
#import numpy as np

#調整對比
def adjust_image(image, alpha=1.0, beta=0):
    # alpha: 對比度 (1.0-3.0)
    # beta: 亮度 (0-100)
    new_image = cv2.convertScaleAbs(image, alpha=alpha, beta=beta)
    return new_image

#載入 YOLO 模型
yolo_model = YOLO("yolov8n.pt")

#用 YOLO 分析主體
def analyze_subject_with_yolo(cv_img_rgb):

    #調整對比
    adjusted_img = adjust_image(cv_img_rgb, alpha = 3, beta = 0)

    #執行 YOLO 偵測
    yolo_results = yolo_model(adjusted_img)

    #取第一張結果
    result = yolo_results[0]

    #取得所有框
    boxes = result.boxes

    #如果沒有偵測到任何主體
    if boxes is None or len(boxes) == 0:
        return {
            "has_subject": False,
            "subject_count": 0,
            "subject_classes": [],
            "subject_main_position": "無明顯主體",
            "subject_area_ratio": 0.0,
            "subject_layout_type": "無明顯主體"
        }

    #取得圖片尺寸
    image_height, image_width = cv_img_rgb.shape[:2]
    image_area = image_width * image_height

    subject_info_list = []

    #逐一整理每個偵測框資訊
    for box in boxes:
        xyxy = box.xyxy[0].cpu().numpy()
        cls_id = int(box.cls[0].cpu().numpy())
        conf = float(box.conf[0].cpu().numpy())

        x1, y1, x2, y2 = xyxy
        w = x2 - x1
        h = y2 - y1
        box_area = w * h

        class_name = result.names[cls_id]

        subject_info = {
            "class_name": class_name,
            "confidence": conf,
            "x1": float(x1),
            "y1": float(y1),
            "x2": float(x2),
            "y2": float(y2),
            "w": float(w),
            "h": float(h),
            "box_area": float(box_area)
        }

        subject_info_list.append(subject_info)

    #主體數量
    subject_count = len(subject_info_list)

    #主體類別
    subject_classes = [item["class_name"] for item in subject_info_list]

    #選擇面積最大的框當主要主體
    main_subject = max(subject_info_list, key=lambda item: item["box_area"])

    #計算主體面積比例
    subject_area_ratio = main_subject["box_area"] / image_area

    #計算主體中心點
    center_x = main_subject["x1"] + main_subject["w"] / 2
    center_y = main_subject["y1"] + main_subject["h"] / 2

    #判斷主體位置（3x3）
    col = min(int(center_x / (image_width / 3)), 2)
    row = min(int(center_y / (image_height / 3)), 2)

    position_names = [
        ["左上", "上中", "右上"],
        ["左中", "中央", "右中"],
        ["左下", "下中", "右下"]
    ]

    subject_main_position = position_names[row][col]

    #判斷主體構圖類型
    if subject_count >= 2:
        subject_layout_type = "多主體"
    else:
        if subject_area_ratio >= 0.35:
            if subject_main_position == "中央":
                subject_layout_type = "中央主體"
            else:
                subject_layout_type = "偏側主體"
        else:
            subject_layout_type = "小型主體"

    return {
        "has_subject": True,
        "subject_count": subject_count,
        "subject_classes": subject_classes,
        "subject_main_position": subject_main_position,
        "subject_area_ratio": float(subject_area_ratio),
        "subject_layout_type": subject_layout_type
    }