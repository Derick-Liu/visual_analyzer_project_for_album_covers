import cv2
import numpy as np

#分析主色
def analyze_main_colors(cv_img_rgb, k=5):
    pixel_data = cv_img_rgb.reshape((-1, 3))
    pixel_data = np.float32(pixel_data)

    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 100, 0.2)

    compactness, labels, centers = cv2.kmeans(
        pixel_data,
        k,
        None,
        criteria,
        10,
        cv2.KMEANS_RANDOM_CENTERS
    )

    centers = np.uint8(centers)
    label_counts = np.bincount(labels.flatten())

    sorted_indices = np.argsort(label_counts)[::-1]
    sorted_centers = centers[sorted_indices]
    sorted_counts = label_counts[sorted_indices]

    main_colors = [tuple(color) for color in sorted_centers]

    return {
        "main_colors": main_colors,
        "main_color_counts": sorted_counts.tolist()
    }

#分析亮度、彩度、明暗對比、彩度對比
def analyze_brightness_and_saturation(gray_img, hsv_img):
    h_channel = hsv_img[:, :, 0]
    s_channel = hsv_img[:, :, 1]
    v_channel = hsv_img[:, :, 2]

    #平均亮度與平均彩度
    mean_brightness = np.mean(v_channel)
    mean_saturation = np.mean(s_channel)

    #明暗對比度（輔助用）
    brightness_contrast_std = np.std(gray_img)

    #明暗對比度（主判斷用）
    p5 = np.percentile(gray_img, 5)
    p95 = np.percentile(gray_img, 95)
    brightness_contrast_range = p95 - p5

    #彩度對比
    saturation_contrast_score = np.std(s_channel)

    #亮度等級
    if mean_brightness < 85:
        brightness_level = "低"
        brightness_text = "這張圖整體偏暗"
    elif mean_brightness < 170:
        brightness_level = "中"
        brightness_text = "這張圖整體亮度中等"
    else:
        brightness_level = "高"
        brightness_text = "這張圖整體偏亮"

    #整體彩度等級
    if mean_saturation < 85:
        saturation_level = "低"
        saturation_text = "這張圖整體彩度偏低"
    elif mean_saturation < 170:
        saturation_level = "中"
        saturation_text = "這張圖整體彩度中等"
    else:
        saturation_level = "高"
        saturation_text = "這張圖整體彩度偏高"

    #明暗對比等級
    if brightness_contrast_range < 60:
        brightness_contrast_level = "低"
    elif brightness_contrast_range < 140:
        brightness_contrast_level = "中"
    else:
        brightness_contrast_level = "高"

    #彩度對比等級
    if saturation_contrast_score < 40:
        saturation_contrast_level = "低"
    elif saturation_contrast_score < 80:
        saturation_contrast_level = "中"
    else:
        saturation_contrast_level = "高"

    return {
        "mean_brightness": float(mean_brightness),
        "brightness_level": brightness_level,
        "brightness_text": brightness_text,
        "mean_saturation": float(mean_saturation),
        "saturation_level": saturation_level,
        "saturation_text": saturation_text,
        "brightness_contrast_std": float(brightness_contrast_std),
        "brightness_contrast_range": float(brightness_contrast_range),
        "brightness_contrast_level": brightness_contrast_level,
        "saturation_contrast_score": float(saturation_contrast_score),
        "saturation_contrast_level": saturation_contrast_level
    }

#分析冷暖色傾向
def analyze_color_temperature(hsv_img):
    h_channel = hsv_img[:, :, 0]
    s_channel = hsv_img[:, :, 1]

    #只保留有明顯彩度的像素
    color_mask = s_channel > 40
    valid_hues = h_channel[color_mask]

    #如果幾乎沒有彩色像素
    if len(valid_hues) == 0:
        return {
            "warm_count": 0,
            "cool_count": 0,
            "color_temperature": "無明顯冷暖傾向"
        }

    #計算暖色與冷色像素數量
    warm_count = np.sum((valid_hues <= 25) | ((valid_hues >= 160) & (valid_hues <= 179)))
    cool_count = np.sum((valid_hues >= 90) & (valid_hues <= 140))

    total_color_pixels = len(valid_hues)
    warm_ratio = warm_count / total_color_pixels
    cool_ratio = cool_count / total_color_pixels

    if warm_ratio > cool_ratio + 0.1:
        color_temperature = "偏暖色"
    elif cool_ratio > warm_ratio + 0.1:
        color_temperature = "偏冷色"
    else:
        color_temperature = "冷暖平衡"

    return {
        "warm_count": int(warm_count),
        "cool_count": int(cool_count),
        "color_temperature": color_temperature
    }