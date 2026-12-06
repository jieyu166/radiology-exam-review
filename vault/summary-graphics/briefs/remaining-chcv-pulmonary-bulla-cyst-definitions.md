---
publish: false
subspecialty:
  - CH
source_concept: pulmonary-bulla-cyst-definitions
source_concepts:
  - pulmonary-bulla-cyst-definitions
source_sha256: e13d7e566e5a76972842fc4b77a0783d51b3a3341ebdabcc1ab1af36ef451c2e
status: image-generated-needs-physician-review
---

# 肺內含氣空間：壁、背景與病程

![[summary-graphics/images/remaining-chcv-pulmonary-bulla-cyst-definitions-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/pulmonary-bulla-cyst-definitions]]

## 範圍與圖中文字

- Bulla 極薄壁且常伴氣腫；cyst 壁可辨；cavity 位於實質病灶內。[^1]
- Pneumatocele 常與感染／外傷相關並隨病程變化。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10902601/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2017/2017-278]]

## 圖像讀回 QA

初稿仿 CT 已改成平面形態圖，最終四欄壁厚與背景差異清楚。圖形不代表尺寸比例，不套原文過度嚴格毫米／深淺限制。待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文肺含氣腔比較圖，白底青綠深藍大字，標題「肺內含氣空間：看壁、背景與病程」。四欄平面剖面小圖，深色代表氣，白底代表肺：1「Bulla 肺大泡」大黑含氣腔，極細可見邊線、旁小氣腫腔，文字「極薄壁」「常伴肺氣腫」；2「Cyst 囊腫」圓形深色含氣腔有薄可辨壁，文字「壁可辨識」「分布依病因」；3「Cavity 空洞」不規則灰色實質結節內有黑色氣腔，文字「結節／腫塊／實變內含氣」；4「Pneumatocele 肺氣囊」薄壁黑腔與小時鐘，文字「常與感染／外傷相關」「可隨時間改變」。下方「Bleb：胸膜內或胸膜下小氣腔」，底部「不能只用大小或壁厚單獨定因」。頁腳「形態示意，非真實CT｜內容待醫師覆核」。不寫固定毫米、尺寸或pneumatocele必定深部。

局部編輯：保留所有文字和版面，但上排四張灰階肺圖全部改為極簡平面圖：白色底，無胸壁、無血管、無肺紋理、無CT照片感。Bulla 只一個黑色大氣腔、極細邊線，旁3個小黑氣腔；Cyst 只一個黑圓和薄灰色可辨壁；Cavity 只不規則灰色實質塊中間一個黑色不規則含氣腔；Pneumatocele 只一個薄灰環黑腔旁時鐘圖示。四圖代表形態而非尺寸，不要寫實紋理。底部Bleb小圖保留。
```
