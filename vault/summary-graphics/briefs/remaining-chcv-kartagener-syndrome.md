---
publish: false
subspecialty:
  - CH
source_concept: kartagener-syndrome
source_concepts:
  - kartagener-syndrome
source_sha256: 6fa4ba180bb40288f282fa30c3e193a3157722f0aaa205606c8bf4af1d8c68e3
status: image-generated-needs-physician-review
---

# Kartagener syndrome：三聯徵

![[summary-graphics/images/remaining-chcv-kartagener-syndrome-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/kartagener-syndrome]]

## 範圍與圖中文字

- 內臟反位、支氣管擴張與慢性鼻竇炎構成典型三聯徵。[^1]
- 屬於 PCD 的表現之一；未見內臟反位不能排除 PCD。[^1]

## 來源查核

[^1]: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0191457 ；https://pubmed.ncbi.nlm.nih.gov/17449765/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2022/2022-353]]

## 圖像讀回 QA

已核對前視 R/L，心臟與胃位於病人右側、肝臟位於病人左側。三聯徵、非所有 PCD 均反位之提示正確。示意未主張單靠 CT 確診，仍待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
製作繁體中文簡潔放射科概念圖，白底深藍青綠配色。標題「Kartagener syndrome」，副標「三聯徵提示纖毛功能異常」。三個並排等寬面板。第一面板「內臟反位 Situs inversus」，前視人體簡化輪廓，明確標R在畫面左邊、L在畫面右邊，心臟心尖朝病人右側即畫面左邊；肝臟位病人左側即畫面右邊；胃位病人右側即畫面左邊。只標心臟、肝、胃，不畫額外器官。第二面板「支氣管擴張 Bronchiectasis」，單獨局部支氣管示意，管腔擴大、壁厚、黏液，不畫胸腔。第三面板「慢性鼻竇炎 Chronic sinusitis」，正面簡化鼻竇圖，雙側上頷竇內淡橘黏膜增厚，不使用真實CT或病例影像。下方青綠提示框「屬於原發性纖毛運動障礙（PCD）的表現之一」，另一行「沒有內臟反位，仍不能排除 PCD」。底部「概念示意｜內容待醫師覆核」。使用大字，精準畫出左右反位，不加百分比、治療或確診主張。
```

## 公開版本紀錄（2026-10-18）

- 經醫師授權，以專案 `Manager.upload()` 上傳 v1：[公開 v1](https://img-hosting.jieyu166.workers.dev/i/NEGSQJo.png)（資產 [[summary-graphics/assets/asset-97a6685e60a991ee]]）。
- 下載公開圖 SHA256 `5522ce49d05ee14b34bbe8a1493babc45f0b64332b9e2e513b853a2c71d97a65`，與本機 v1 相符。
- concept callout 改為公開 URL，移除 brief 連結，維持「待醫師覆核」；上傳發布不等於醫師覆核。
- 部署：commit `83c0b925`，[Actions run 39049637914](https://github.com/jieyu166/radiology-exam-review/actions/runs/39049637914) build／deploy 成功；線上確認圖片正常顯示。
