---
publish: false
subspecialty:
  - CV
source_concept: cardiac-mri-iron-overload
source_concepts:
  - cardiac-mri-iron-overload
source_sha256: 635e8d79018b709c5f8f126908a33803a5edf90b281414d6856baa2cca1eceb9
status: image-generated-needs-physician-review
---

# 心肌鐵沉積：T2* 下降

![[summary-graphics/images/remaining-chcv-cardiac-mri-iron-overload-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/cardiac-mri-iron-overload]]

## 範圍與圖中文字

- 較多鐵造成較快訊號衰減與較短 T2*。[^1]
- 1.5 T 標準多迴波 GRE：>20、10–20、<10 ms 對應風險分層；不可直接跨磁場套用。[^1]
- 室間隔 ROI 避假影，心肝須分別評估。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC5633041/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC7066763/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目



## 圖像讀回 QA

曲線單調下降且紅線較快；1.5 T 條件與三段值已核對。初稿仿 MRI 小圖已替換抽象 ROI 示意，ROI 在室間隔壁內。原筆記『T1 升高可見鐵過载』方向易誤，未沿用，請醫師覆核原筆記。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文心肌鐵沉積資訊圖，白底深藍青綠大字。標題「心肌鐵沉積：T2* 下降」。左側圖是兩條示意訊號衰減曲線，橫軸「TE」、縱軸「訊號」，紅色曲線下降快速，標「鐵較多：衰減較快」；藍色曲線下降緩慢，標「鐵較少」。兩曲線同一起點，均單調下降，紅線始終在藍線下方。右側3階卡明確標適用「1.5 T、標準多迴波 GRE」：第一「T2* >20 ms：較低風險」第二「10–20 ms：中度風險」第三「<10 ms：較高風險」。底部「室間隔 ROI，避開磁化率假影」「心肌鐵與肝鐵須分別評估」「不同磁場／序列不可直接套同一閾值」。頁腳「概念曲線示意｜內容待醫師覆核」。不寫T1升高，不虛構實測數據或治療指令。

局部編輯：只修改左下角的灰階心臟小圖：刪除仿真MRI影像，替換為白底平面抽象心肌短軸示意，一個深灰厚圓環為左心室、一個貼在左側的小灰新月為右心室，青綠小 ROI 放在兩心室之間的室間隔灰色壁內，不碰心腔，沒有照片紋理。加小字「ROI 示意」。其他曲線數字與文字完全保留。
```
