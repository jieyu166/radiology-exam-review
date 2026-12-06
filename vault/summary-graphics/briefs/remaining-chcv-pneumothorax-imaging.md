---
publish: false
subspecialty:
  - CH
source_concept: pneumothorax-imaging
source_concepts:
  - pneumothorax-imaging
source_sha256: 41c2002fa9f8fe6a0b6fce3e727bf1b49f9a34cb0c103897cb23636fbcec226b
status: image-generated-needs-physician-review
---

# 氣胸：胸膜線與線外無肺紋

![[summary-graphics/images/remaining-chcv-pneumothorax-imaging-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/pneumothorax-imaging]]

## 範圍與圖中文字

- 臟層胸膜線外有氣體，缺乏肺血管紋理。[^1]
- 仰臥位注意 deep sulcus，並辨認皮膚皺褶與肺大泡等擬似病灶。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC558461/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC4877351/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2017/2017-240]]
- [[questions/2022/2022-277]]

## 圖像讀回 QA

已核對胸膜腔與肺紋界限；初稿『線外無肺紋』錯誤引線已移除，擬似病灶自行加寫的過度簡化文字與仿真圖已刪。最終解剖示意清楚，待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射教學圖，白底深藍青綠大字，標題「氣胸：胸膜線外找不到肺紋」。左側平面半胸示意：外側胸壁弧形，內側有縮小肺輪廓與分枝肺紋，兩者之間為清楚空白含氣胸膜腔。引線標「臟層胸膜線」「胸膜腔氣體」「線外無肺紋」，線外區域完全不能畫肺血管。右側三卡「直立位：常在肺尖外側找胸膜線」「仰臥位：注意 deep sulcus sign」「擬似病灶：皮膚皺褶、巨大肺大泡」。下方重要提醒「病人不穩定且疑張力性氣胸：不可為等影像延誤處置」，但不給侵入處置細節。頁腳「解剖示意，非真實胸片｜內容待醫師覆核」。不用吸收速率、純氧或管線治療建議，不畫真實X光。

編輯1：局部修正：左圖「線外無肺紋」青綠引線末端現在誤指粉色肺內，請將末端圓點移到其左側、胸壁和肺之間空白胸膜腔，不能碰到粉色肺。右下第三卡簡化為純文字，只保留標題「擬似病灶：皮膚皺褶、巨大肺大泡」及一句「不確定時，結合既有影像與適當進一步檢查。」刪除第三卡兩張圖與全部原有括號說明，避免對皮膚或大泡作不精確絕對判讀。其他內容保留。

編輯2：只刪除左圖「線外無肺紋」文字框右側的青綠斜引線與末端青綠圓點，連同圓點白色邊框全部移除。文字框保留，但沒有任何引線。被刪處恢复正常粉色肺底及肺紋。其他全部不變。
```

## 公開版本紀錄（2026-10-18）

- 經醫師授權，以專案 `Manager.upload()` 上傳 v1：[公開 v1](https://img-hosting.jieyu166.workers.dev/i/OXbEWM1.png)（資產 [[summary-graphics/assets/asset-f1ce7ef17353d2ec]]）。
- 下載公開圖 SHA256 `e905641f9b1de3acc8c0e711bbf28f1ef496e180b942b1203f650ca82ba55417`，與本機 v1 相符。
- concept callout 改為公開 URL，移除 brief 連結，維持「待醫師覆核」；上傳發布不等於醫師覆核。
- 部署：commit `83c0b925`，[Actions run 39049637914](https://github.com/jieyu166/radiology-exam-review/actions/runs/39049637914) build／deploy 成功；線上確認圖片正常顯示。
