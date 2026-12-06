---
publish: false
subspecialty:
  - CH
source_concept: empyema-necessitans
source_concepts:
  - empyema-necessitans
source_sha256: 6f7c2664bbbd30ce952f693398938b6429874b506f25fda7020f8581fa6eb1e4
status: image-generated-needs-physician-review
---

# Empyema necessitans：膿胸穿出胸壁

![[summary-graphics/images/remaining-chcv-empyema-necessitans-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/empyema-necessitans]]

## 範圍與圖中文字

- 膿胸穿過胸壁至鄰近軟組織，形成相通積液。[^1]
- CT 應追蹤胸膜腔至胸壁的相通管道。[^1]
- 考慮結核、放線菌及其他感染，不以固定比例判斷病原。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC11325251/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC11611380/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2017/2017-155]]

## 圖像讀回 QA

已核對剖面層次：肺、胸膜腔、肋骨胸壁、皮下；黃色膿液連續由胸膜腔穿肋間至皮下，未誤穿支氣管。示意皮膚完整不代表所有病程均完整。待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射科概念圖，白底、深藍標題、青綠框，大字。標題「Empyema necessitans：膿胸穿出胸壁」。中央大圖為簡化胸壁局部剖面，由左至右清楚畫「肺」「胸膜腔」「肋骨與胸壁」「皮下組織」。肺為淡藍、胸壁粉色並畫兩個肋骨切面。胸膜腔有黃色膿液袋，一條連續黃色通道穿過兩肋骨之間到胸壁外的皮下黃色膿瘍；通道不得穿肺或支氣管，皮膚仍完整。箭頭順黃色通道向外，標「膿胸」「相通管道」「胸壁膿瘍」。下方三張文字卡：「CT：確認胸膜腔與胸壁積液相通」「病原：考慮結核、放線菌及其他感染」「臨床：胸壁腫塊，可能紅腫疼痛」。底部重点「穿出胸壁；不是支氣管胸膜瘻」，頁脚「局部解剖示意｜內容待醫師覆核」。不寫固定病原百分比、不畫處置器械或真實CT。
```
