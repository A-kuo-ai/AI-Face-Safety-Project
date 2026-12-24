# AI 人臉影像替換技術研究與安全展示

> 兩人期末專題｜Google Colab｜Python｜GitHub

## 1. 專題定位

本專題研究人臉偵測、臉部區域定位與影像替換的基本概念。為避免冒用真人身分或製作誤導性深偽內容，本專題**不執行真人身分轉移**；展示時會把偵測到的人臉區域替換成虛構的幾何風格 Avatar，並提供馬賽克匿名化作為對照。

## 2. 研究目標

1. 使用 OpenCV Haar Cascade 偵測影像中的人臉。
2. 定位人臉區域並比較原圖、Avatar 替換與馬賽克匿名化結果。
3. 記錄偵測成功率、處理時間與不同影像條件下的限制。
4. 討論人臉影像技術的隱私、同意與誤導風險。

## 3. 專案架構

```text
AI-Face-Safety-Project/
├── README.md
├── requirements.txt
├── notebooks/
│   └── AI_Face_Safety_Demo.ipynb
├── src/
│   └── face_demo.py
├── data/
│   └── README.md
├── results/
│   ├── original/
│   └── output/
├── screenshots/
└── report/
    ├── experiment_plan.md
    ├── final_report.md
    └── presentation_outline.md
```

## 4. Google Colab 執行方式

1. 將 `notebooks/AI_Face_Safety_Demo.ipynb` 上傳至 Google Colab。
2. 在「執行階段 → 變更執行階段類型」選擇 GPU（若課程要求）。
3. 依序執行 Notebook。
4. 上傳**自己拍攝且取得同意**的測試照片，或使用可合法使用的合成測試圖。
5. 保存輸出結果與截圖至 `results/`、`screenshots/`。

注意：本專題使用的 OpenCV Haar Cascade 主要在 CPU 執行；Colab GPU 是課程環境要求，並非此基礎流程的必要條件。不要宣稱程式使用了 GPU 加速。

## 5. 安全與倫理

- 僅使用本人或已取得明確同意的影像。
- 不把輸出冒充真實照片或真實人物言行。
- 不使用公眾人物、同學或他人照片進行未經同意的身分替換。
- 發布成果時標示「AI 虛構 Avatar 示範」。
- 不上傳含個資的原始照片至公開 GitHub；`data/` 僅放說明文件。

## 6. 實驗成果

請將實際測量值填入 `report/experiment_plan.md` 和 `report/final_report.md`。此專案不預填虛構數據。
