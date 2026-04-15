import pandas as pd

#印出單張圖片摘要
def print_image_summary(result):
    print("\n----------------------")
    print("image_name:", result["image_name"])
    print("main_color_1:", result["main_colors"][0] if len(result["main_colors"]) > 0 else None)
    print("brightness_level:", result["brightness_level"])
    print("brightness_contrast_level:", result["brightness_contrast_level"])
    print("saturation_level:", result["saturation_level"])
    print("saturation_contrast_level:", result["saturation_contrast_level"])
    print("color_temperature:", result["color_temperature"])
    print("composition_main_region:", result["composition_main_region"])
    print("visual_density_level:", result["visual_density_level"])
    print("subject_layout_type:", result["subject_layout_type"])


#將分析結果整理後輸出成 CSV
def save_results_to_csv(results, output_csv_path):
    if len(results) == 0:
        print("沒有結果可輸出。")
        return

    cleaned_results = []

    for result in results:
        cleaned_result = {
            "image_name": result["image_name"],
            "width": result["width"],
            "height": result["height"],
            "mean_brightness": round(result["mean_brightness"], 2),
            "brightness_level": result["brightness_level"],
            "brightness_contrast_std": round(result["brightness_contrast_std"], 2),
            "brightness_contrast_range": round(result["brightness_contrast_range"], 2),
            "brightness_contrast_level": result["brightness_contrast_level"],
            "mean_saturation": round(result["mean_saturation"], 2),
            "saturation_level": result["saturation_level"],
            "saturation_contrast_score": round(result["saturation_contrast_score"], 2),
            "saturation_contrast_level": result["saturation_contrast_level"],
            "color_temperature": result["color_temperature"],
            "composition_main_region": result["composition_main_region"],
            "composition_horizontal": result["composition_horizontal"],
            "composition_vertical": result["composition_vertical"],
            "visual_density_score": round(result["visual_density_score"], 4),
            "visual_density_level": result["visual_density_level"],
            "has_subject": result["has_subject"],
            "subject_count": result["subject_count"],
            "subject_classes": ", ".join(result["subject_classes"]) if result["subject_classes"] else "",
            "subject_main_position": result["subject_main_position"],
            "subject_area_ratio": round(result["subject_area_ratio"], 4) if result["subject_area_ratio"] is not None else None,
            "subject_layout_type": result["subject_layout_type"]
        }

        #把主色拆成多個欄位
        main_colors = result["main_colors"]
        for i in range(5):
            if i < len(main_colors):
                cleaned_result[f"main_color_{i+1}"] = str(main_colors[i])
            else:
                cleaned_result[f"main_color_{i+1}"] = None

        cleaned_results.append(cleaned_result)

    df = pd.DataFrame(cleaned_results)

    #調整欄位順序
    column_order = [
        "image_name",
        "width",
        "height",
        "main_color_1",
        "main_color_2",
        "main_color_3",
        "main_color_4",
        "main_color_5",
        "mean_brightness",
        "brightness_level",
        "brightness_contrast_std",
        "brightness_contrast_range",
        "brightness_contrast_level",
        "mean_saturation",
        "saturation_level",
        "saturation_contrast_score",
        "saturation_contrast_level",
        "color_temperature",
        "composition_main_region",
        "composition_horizontal",
        "composition_vertical",
        "visual_density_score",
        "visual_density_level",
        "has_subject",
        "subject_count",
        "subject_classes",
        "subject_main_position",
        "subject_area_ratio",
        "subject_layout_type"
    ]

    df = df[column_order]
    df.to_csv(output_csv_path, index=False, encoding="utf-8-sig")

    print("CSV 已輸出：", output_csv_path)