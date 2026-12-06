---
publish: false
subspecialty:
  - CH
source_concept: thoracic-lymphoma-hd-nhl
source_concepts:
  - thoracic-lymphoma-hd-nhl
source_sha256: 3c8399d56ea894d244a3df008114796dcfd1e6821dfc0e0cabd427f121404cea
status: image-generated-needs-physician-review
---

# 胸腔淋巴瘤：HL 與 NHL

![[summary-graphics/images/remaining-chcv-thoracic-lymphoma-hd-nhl-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/thoracic-lymphoma-hd-nhl]]

## 範圍與圖中文字

- HL 與 NHL 可有縱膈淋巴結腫塊，影像重疊。[^1]
- NHL 型別多元，胸腔外結病變範圍廣。[^1]
- 影像評估侵犯範圍，組織分型需病理，不沿用CT一律首選監測。[^1]

## 來源查核

[^1]: https://pubmed.ncbi.nlm.nih.gov/28287948/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC10606219/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC3490464/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目



## 圖像讀回 QA

已逐張視覺讀回，核心關係與限制清楚，內容待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射概念图白底深藍青綠，標題「胸腔淋巴瘤：HL 與 NHL」。左卡「Hodgkin lymphoma」下「可見前上縱膈淋巴結腫塊」，用抽象群聚結節符號。右卡「Non-Hodgkin lymphoma」下「型別多元」「注意肺、胸膜與其他結外侵犯」，用群聚結節加肺與胸膜符號，不畫假CT。中下方共同欄「影像可重疊」「未治療時鈣化少見」「評估範圍、鄰近結構與治療反應」。底部最大提醒「組織分型需病理，不能只靠 CT 區分」「影像模態依淋巴瘤型別與臨床目的選擇」。不写固定比例、CT一律首選、PET閾值或治療。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
