---
publish: false
source_concept: als-imaging
status: physician-reviewed
graphic_type: 單一疾病
source_sha256: 3e120cc18c86f93f269868a94740fc37dd51b01173f2986654f990ed25f7ab88
---

# ALS：MRI提示徵象

來源：[[concepts/als-imaging]]

## 圖中文字

- Bright tongue：舌肌T1高訊號。[^1]
- 機轉：慢性去神經後脂肪取代。[^1]
- Motor band：precentral cortex於T2／SWI低訊號。[^1]
- CST：皮質脊髓束可見T2／FLAIR高訊號。[^1]

## 圖面構圖

三個解剖位置：舌肌、運動皮質、皮質脊髓束。繁體中文、保留英文medical terms；示意圖，不模擬真實病例。大字、留白，每格一個辨識重點。不得新增診斷效能、固定百分比、治療建議或未列的影像表現。

## 出處與狀態

本稿從現有概念筆記及其逐項註腳濃縮；保留原編號與原出處文字。既有evidence的verified屬前次流程狀態，並不代表本次已重新讀取所有原始文獻，也不代表醫師已審核生成圖。本張 Summary 圖已於 2026-09-25 由醫師確認覆核；不代表概念全文或其他圖片已覆核。

[^1]: *Amyotrophic lateral sclerosis*. Radiopaedia.org（輔助來源；實際查證 accessed 2026-06-20）：**motor band sign＝precentral gyrus 雙側 SWI 低訊號（鐵沉積）**;**corticospinal tract T2 高訊號（internal capsule 最早）**;bulbar 侵犯可見 **bright tongue sign（舌肌 T1 高訊號、脂肪取代）**。另 Arq Neuropsiquiatr. 2014;72(7):572（官方 2017 詳解所引）。

## 本輪來源核對（2026-09-05）

病例MRI／脂肪抑制佐證bright tongue脂肪成分；系統性分析支持CST T2高與motor band。徵象並非每位患者均有，亦非單憑MRI確診。
圖片來源 
- bright tongue [https://doi.org/10.1016/j.radcr.2025.05.044](https://doi.org/10.1016/j.radcr.2025.05.044 "Persistent link using digital object identifier")
- motor band, CST from [statdx: Amyotrophic Lateral Sclerosis (ALS)](https://app.statdx.com/document/amyotrophic-lateral-sclerosis-als/cef8f538-52a0-4590-b14d-3578e9214330?term=Amyotrophic%20lateral%20sclerosis&searchType=documents&category=All&documentTypeFilters=all)
- [本輪核對來源 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10480437/)
- [本輪核對來源 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9468579/)

狀態：可送imagegen；僅核對本圖短句範圍，不解除原concept其餘待覆核事項。

## Summary 圖

![[summary-graphics/images/als-imaging-v2.png]]

> [!success] 醫師已覆核
> 已把慢性去神經脂肪取代限定在Bright tongue欄；T1句已補回，motor band/CST文字確認。


## 2026-09-25 v2：醫師覆核與圖片來源

依醫師確認更新頁尾為兩行：

- 醫師已覆核
- 圖片來源：StatDx, Radiology Case Reports

來源依醫師指示與既有紀錄：Bright tongue 為 Radiology Case Reports（DOI 10.1016/j.radcr.2025.05.044）；motor band 與 CST 為上方 StatDx 章節連結。本次未重新下載或查證原始病例。以原有 MRI 為編輯輸入；已視覺讀回三欄文字與新頁尾，未宣稱逐像素一致。

圖片管理：[[summary-graphics/assets/asset-d1c0f547074be336]]。保留 v1 與歷史 URL；v2 尚未上傳或部署。

### 精確編輯提示詞（內建 imagegen）

```text
Edit this existing ALS medical infographic. Change ONLY the bottom footer area BELOW the horizontal navy line. Replace old footer with TWO centered lines in legible navy typography:
醫師已覆核
圖片來源：StatDx, Radiology Case Reports
Preserve absolutely everything above the horizontal line: title, all three REAL supplied MRI images (do not redraw, regenerate, retouch or alter anatomy, signals, lesions, arrows or cropping), all icons, all existing medical text, panel borders and layout. Same canvas size. Do not add any other text or sources. Only bottom footer typography edits.
```


## v2 Cloudflare 上傳（2026-09-25）

[公開新版](https://img-hosting.jieyu166.workers.dev/i/u1MHcRS.png)。已下載公開圖片，與本機 SHA256 一致：`0c03a4ee6a6ad9d6835b36bbe47c6353fb8da1fbd6c6edf18cddc0f01bec2e00`。部署結果見本次發布紀錄。


## 正式部署完成（2026-09-25）

[網站概念頁](https://jieyu166.github.io/radiology-exam-review/#/concept/als-imaging)。提交 `134887cb4b5ed6536a899bb9d14fca169f0d5d6d`；[GitHub Actions](https://github.com/jieyu166/radiology-exam-review/actions/runs/36091700049) 建置、驗證、smoke tests 與部署皆成功。已以瀏覽器確認新版圖片及醫師已覆核標示，公開圖片 SHA256 與本機一致。先前尚未上傳／部署字樣為編輯階段歷史紀錄，本節為最新狀態。
