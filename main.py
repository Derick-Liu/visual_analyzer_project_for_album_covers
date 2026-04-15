import os

from analyzer.subject_detection import analyze_subject_with_yolo
from analyzer.export_utils import print_image_summary, save_results_to_csv
from analyzer.image_utils import load_image_data
from analyzer.color_analysis import (analyze_main_colors, analyze_brightness_and_saturation, analyze_color_temperature)
from analyzer.composition_analysis import analyze_composition, analyze_visual_density

#整合資料夾多張圖片分析
def analyze_image_folder(folder_path):
    #支援的圖片副檔名
    valid_extensions = [".jpg", ".jpeg", ".png", ".bmp", ".webp"]

    #檢查資料夾是否存在
    if not os.path.exists(folder_path):
        print("找不到資料夾：", folder_path)
        return []

    #取得資料夾內所有圖片檔
    image_files = []
    for file_name in os.listdir(folder_path):
        file_ext = os.path.splitext(file_name)[1].lower()
        if file_ext in valid_extensions:
            image_files.append(file_name)

    #依檔名排序，讓輸出順序固定
    image_files.sort()

    #如果沒有找到圖片
    if len(image_files) == 0:
        print("資料夾內沒有可分析的圖片。")
        return []

    print(f"共找到 {len(image_files)} 張圖片。")

    results = []

    #逐張分析
    for image_file in image_files:
        image_path = os.path.join(folder_path, image_file)
        print(f"\n正在分析：{image_file}")

        result = analyze_single_image(image_path)

        if result is not None:
            results.append(result)
        else:
            print(f"分析失敗：{image_file}")

    return results

#整合單張圖片分析
def analyze_single_image(image_path):
    image_data = load_image_data(image_path)

    if image_data is None:
        return None

    cv_img_rgb = image_data["cv_img_rgb"]
    gray_img = image_data["gray_img"]
    hsv_img = image_data["hsv_img"]

    height, width = gray_img.shape
    image_name = os.path.basename(image_path)

    main_color_result = analyze_main_colors(cv_img_rgb)
    brightness_saturation_result = analyze_brightness_and_saturation(gray_img, hsv_img)
    color_temperature_result = analyze_color_temperature(hsv_img)
    composition_result = analyze_composition(gray_img)
    visual_density_result = analyze_visual_density(gray_img)
    yolo_result = analyze_subject_with_yolo(cv_img_rgb)

    result = {
        "image_name": image_name,
        "image_path": image_path,
        "width": int(width),
        "height": int(height)
    }

    result.update(main_color_result)
    result.update(brightness_saturation_result)
    result.update(color_temperature_result)
    result.update(composition_result)
    result.update(visual_density_result)
    result.update(yolo_result)

    return result

#先做單張圖片測試
def main():
    project_dir = os.path.dirname(os.path.abspath(__file__))

    #要分析的圖片資料夾
    folder_path = os.path.join(project_dir, "images")

    #輸出資料夾
    output_dir = os.path.join(project_dir, "output")

    #CSV 輸出路徑
    output_csv_path = os.path.join(output_dir, "result_table.csv")

    #如果 output 資料夾不存在，就建立它
    os.makedirs(output_dir, exist_ok=True)

    results = analyze_image_folder(folder_path)

    if len(results) == 0:
        print("沒有分析到任何圖片。")
        return

    print("\n=== 全部圖片分析完成 ===")
    print(f"成功分析 {len(results)} 張圖片。")

    #印出每張圖片的簡要結果
    for result in results:
        print_image_summary(result)

    #輸出 CSV
    save_results_to_csv(results, output_csv_path)

if __name__ == "__main__":
    main()