# Album Cover Visual Analyzer 專輯封面視覺分析器－－以Deca Joins專輯為例

這是一個以 Python 開發的封面視覺分析工具，可批次分析專輯封面的色彩、亮度、構圖、視覺密度與主體分布，並輸出結構化結果表格。

這個專案的出發點，是希望把原本偏主觀的視覺印象，轉換成可以整理、比較與分析的圖像特徵。以專輯封面為分析對象，我使用 Python 建立一套視覺分析流程，從主色、亮度、明暗對比、彩度、彩度對比、冷暖色傾向、構圖重心、視覺密度，到 YOLO 主體偵測，逐步將設計圖像拆解成可量化的結果。

專案目前支援：
- 單張圖片分析
- 資料夾內多張圖片批次分析
- 將分析結果輸出成 CSV 表格

## 專案目標

這個專案的目標，是將原本較主觀的視覺印象，轉換成可以整理、比較與分析的圖像特徵。

例如，一張封面常會被描述成：
- 偏暗
- 偏冷色
- 對比強
- 構圖集中
- 視覺密度高

這個專案希望將這些描述，轉換成具體可整理的分析結果，並建立成一套可重複使用的圖片分析流程。

## 主要功能

### 色彩分析
- 主色擷取
- 平均亮度分析
- 明暗對比分析
- 平均彩度分析
- 彩度對比分析
- 冷暖色傾向分析

### 構圖與版面分析
- 構圖明暗重心分析
- 視覺密度 / 版面密度分析

### 主體偵測
- 使用 YOLO 進行主體偵測
- 判斷是否有明顯主體
- 分析主體位置
- 分析主體面積比例
- 輸出主體構圖類型

### 批次處理與結果輸出
- 支援資料夾內多張圖片批次分析
- 終端機摘要輸出
- CSV 結果表輸出

## 分析流程

主程式會依序完成以下流程：

1. 從 `images/` 資料夾讀取圖片
2. 建立 RGB、灰階與 HSV 版本
3. 執行色彩分析
   - 主色擷取
   - 亮度分析
   - 明暗對比分析
   - 彩度分析
   - 彩度對比分析
   - 冷暖色傾向分析
4. 執行構圖與版面分析
   - 構圖明暗重心分析
   - 視覺密度分析
5. 使用 YOLO 進行主體偵測
   - 主體數量
   - 主體位置
   - 主體面積比例
   - 主體構圖類型
6. 輸出終端機摘要與 CSV 分析表

## 使用技術

- Python
- OpenCV
- NumPy
- matplotlib
- pandas
- Ultralytics YOLO

## 專案結構

```text
visual_analyzer_project/
├─ assets/
├─ images/
├─ output/
├─ scripts/
├─ analyzer/
│  ├─ __init__.py
│  ├─ image_utils.py
│  ├─ color_analysis.py
│  ├─ composition_analysis.py
│  ├─ subject_detection.py
│  └─ export_utils.py
├─ main.py
├─ README.md
├─ requirements.txt
└─ .gitignore
```

## 使用方式

### 將圖片放入 `images/` 資料夾
- 你可以放入一張或多張圖片，程式會自動讀取並分析。

### 1. 建立並啟用虛擬環境
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. 安裝套件
```bash
pip install -r requirements.txt
```

### 3. 執行主程式
```bash
python main.py
```

## 輸出結果

程式執行後，會產生兩種結果：

### 1. 終端機摘要

每張圖片會顯示簡要分析結果，例如：
- 第一主色
- 亮度等級
- 明暗對比等級
- 彩度等級
- 彩度對比等級
- 冷暖色傾向
- 構圖重心區域
- 視覺密度等級
- 主體構圖類型

![在資料夾中找到幾張圖片，批次分析](assets/find_image_and_analyze.png)
![分析結果，顯示於終端](assets/analyze_results.png)
![最後輸出成CSV](assets/results_CSV.png)

### 2. CSV 分析表

所有圖片的分析結果會整理成 CSV，輸出到：
```bash
output/result_table.csv
```

CSV 中會包含：

- 基本資訊（檔名、尺寸）
- 主色
- 亮度與對比
- 彩度與彩度對比
- 冷暖色傾向
- 構圖資訊
- 視覺密度
- YOLO 主體分析結果

![CSV成果-1](assets/CSV_1.png)
![CSV成果-2](assets/CSV_2.jpg)

### 幾張分析結果
![在分析結果中取四張做比較](assets/Comparison.jpg)

## 模組化設計

專案目前採用第一層模組化設計，將主要功能拆分為不同模組：

- `image_utils.py`：圖片讀取與格式轉換
- `color_analysis.py`：色彩、亮度、彩度與冷暖色分析
- `composition_analysis.py`：構圖與視覺密度分析
- `subject_detection.py`：YOLO 主體偵測
- `export_utils.py`：終端機摘要與 CSV 輸出

`main.py` 則負責整合分析流程與批次執行。

## 專案特色

- 將主觀視覺印象轉換成可整理的分析結果
- 同時結合色彩、亮度、構圖與主體資訊
- 支援多張圖片批次分析
- 可輸出結構化結果表格
- 具備後續擴充成更完整視覺分析工具的基礎

## 未來可延伸方向

- 訓練更適合封面分析的自訂 YOLO 模型
- 加入互動式前端介面
- 建立多張圖片比較儀表板
- 進一步做設計風格分群或分類


