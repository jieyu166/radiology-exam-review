---
publish: false
subspecialty:
  - CH
source_concept: ards-pulmonary-edema-differential
source_concepts:
  - ards-pulmonary-edema-differential
source_sha256: 89a988f6a9b27699c93fdd1354fc1d6f09a1862c7d3280cf0d920f0fe8303da6
status: image-generated-needs-physician-review
---

# 肺水腫：心因性與 ARDS 線索

![[summary-graphics/images/remaining-chcv-ards-pulmonary-edema-differential-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/ards-pulmonary-edema-differential]]

## 範圍與圖中文字

- 心因性水腫可伴心臟擴大、血管重分布、平滑間隔增厚與積液。[^1]
- ARDS 常見不均勻雙側陰影及依賴區實變。[^1]
- 影像重疊且病因可共存，需臨床和心功能整合。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6389074/ ；https://pubmed.ncbi.nlm.nih.gov/2667683/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2017/2017-276]]
- [[questions/2020/2020-390]]

## 圖像讀回 QA

已逐張視覺讀回，核心與限制清楚，待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射概念圖白底深藍青綠，標題「肺水腫：心因性與 ARDS 線索」。左右兩欄三個圖示文字卡。左「心因性」下「心臟擴大／血管重分布」「平滑間隔增厚」「胸腔積液」，用心輪廓、平滑網格、水滴純圖示。右「ARDS」下「雙側不均勻陰影」「依賴區實變」「結合急性肺損傷情境」，用散佈斑塊、標依賴區的小方塊、病史圖示。底部大字「表現可重疊，兩種病因亦可共存」「需整合心功能、臨床與病程」。不要絕對無積液或心大小正常，不提供PCWP固定階段。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
