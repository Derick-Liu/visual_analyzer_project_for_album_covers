import cv2
import numpy as np

#分析構圖明暗重心（以模糊後 4a 為主）
def analyze_composition(gray_img):
    #做高斯模糊，降低細碎雜訊影響
    blurred_gray = cv2.GaussianBlur(gray_img, (41, 41), 0)

    #做 Laplacian，取得明暗變化強度
    laplacian = cv2.Laplacian(blurred_gray, cv2.CV_64F)
    contrast_map = np.absolute(laplacian)
    contrast_map = np.uint8(contrast_map)

    height, width = contrast_map.shape
    cell_height = height // 3
    cell_width = width // 3

    grid_scores = np.zeros((3, 3), dtype=np.float32)

    #逐格計算分數
    for row in range(3):
        for col in range(3):
            y1 = row * cell_height
            y2 = (row + 1) * cell_height if row < 2 else height

            x1 = col * cell_width
            x2 = (col + 1) * cell_width if col < 2 else width

            cell = contrast_map[y1:y2, x1:x2]
            grid_scores[row, col] = np.sum(cell)

    max_index = np.unravel_index(np.argmax(grid_scores), grid_scores.shape)
    max_row, max_col = max_index

    position_names = [
        ["左上", "上中", "右上"],
        ["左中", "中央", "右中"],
        ["左下", "下中", "右下"]
    ]

    composition_main_region = position_names[max_row][max_col]

    if max_col == 0:
        composition_horizontal = "偏左"
    elif max_col == 1:
        composition_horizontal = "偏中"
    else:
        composition_horizontal = "偏右"

    if max_row == 0:
        composition_vertical = "偏上"
    elif max_row == 1:
        composition_vertical = "偏中"
    else:
        composition_vertical = "偏下"

    return {
        "composition_main_region": composition_main_region,
        "composition_horizontal": composition_horizontal,
        "composition_vertical": composition_vertical,
        "composition_grid_scores": grid_scores.tolist()
    }


#分析視覺密度
def analyze_visual_density(gray_img):
    #做高斯模糊，降低細碎雜訊影響
    blurred_gray = cv2.GaussianBlur(gray_img, (7, 7), 0)

    #做 Laplacian，取得明暗變化強度
    laplacian = cv2.Laplacian(blurred_gray, cv2.CV_64F)
    contrast_map = np.absolute(laplacian)
    contrast_map = np.uint8(contrast_map)

    #設定高變化區域門檻
    threshold_value = 6
    density_mask = contrast_map > threshold_value

    #計算視覺密度分數
    visual_density_score = np.sum(density_mask) / density_mask.size

    if visual_density_score < 0.10:
        visual_density_level = "低"
    elif visual_density_score < 0.25:
        visual_density_level = "中"
    else:
        visual_density_level = "高"

    return {
        "visual_density_score": float(visual_density_score),
        "visual_density_level": visual_density_level
    }