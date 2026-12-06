---
publish: false
subspecialty:
  - CH
source_concept: septic-pulmonary-emboli
source_concepts:
  - septic-pulmonary-emboli
source_sha256: 3dcfd3770115766f4aad7c47820bbbd44725b8f0a5d35eef86001f78b92653ed
status: image-generated-needs-physician-review
---

# 敗血性肺栓塞

![[summary-graphics/images/remaining-chcv-septic-pulmonary-emboli-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/septic-pulmonary-emboli]]

## 範圍與圖中文字

- 多發周邊結節、部分空洞、胸膜下楔形病灶，需整合感染證據。[^1]
- Feeding vessel sign 非特異，鄰近血管不一定真正供血。[^1]

## 來源查核

[^1]: https://doi.org/10.2214/AJR.05.0681 ；https://doi.org/10.1148/radiology.174.1.2294550；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2022/2022-268]]

## 圖像讀回 QA

已讀回周邊多發病灶與空洞，楔形病灶底邊朝胸膜；圖中未誇大特定供血血管。未將多階段當作排除轉移的絕對條件。待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射資訊圖白底深藍青綠大字。標題「敗血性肺栓塞 Septic pulmonary emboli」。左側雙肺平面示意，有多發大小不同的周邊結節，較多在下肺，部分有白色中央空洞，少量胸膜下楔形實質病灶，標「周邊多發結節」「部分空洞」「胸膜下楔形病灶」。右側三卡「臨床：菌血症、發燒」「感染源：右心心內膜炎／感染導管／感染性血栓」「追蹤：病灶可處於不同階段」。底部獨立提示「Feeding vessel sign 非特異：鄰近血管不一定真正供血」「需結合感染證據；勿只靠單一徵象」。頁腳「概念示意｜內容待醫師覆核」。不要造CT，不畫保證動脈直接進結節的箭頭，不寫肺轉移結節必定大小相同，不給百分比。
```
