---
publish: false
subspecialty:
  - CV
  - CH
  - PED
source_concept: scimitar-syndrome
source_concepts:
  - scimitar-syndrome
source_sha256: 14b4976baed63b1ba8612606f038e1e6043dc09d6b30e617d15ec971ba66c5c4
status: image-generated-needs-physician-review
---

# Scimitar syndrome：彎刀靜脈

![[summary-graphics/images/remaining-chcv-scimitar-syndrome-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/scimitar-syndrome]]

## 範圍與圖中文字

- 右肺異常肺靜脈典型引流至 IVC，可合併右肺發育不良。[^1]
- 需用 CT/MR 確認引流終點，不能只靠彎刀形外觀。[^1]

## 來源查核

[^1]: https://pubmed.ncbi.nlm.nih.gov/29550261/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC3420561/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2018/2018-236]]
- [[questions/2020/2020-394]]

## 圖像讀回 QA

已核對 R/L：較小肺及彎刀靜脈在病人右側；異常靜脈接 IVC，箭頭流入 IVC。簡化背景血管不作精細心臟解剖判讀，待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射概念圖白底深藍青綠，標題「Scimitar syndrome：彎刀靜脈」。簡化正面雙肺，病人右側在畫面左，明標 R；病人左側在畫面右，標 L。右肺比左肺小。右肺內有一條青綠彎曲靜脈，由肺門附近向下彎向內側，最終接中央下方藍色下腔靜脈 IVC，標「右肺異常肺靜脈」「匯入 IVC」。這條彎刀靜脈只能在畫面左側即病人右肺內；不要畫成支氣管、不要連左心房。心臟只淡灰輪廓不詳細畫心腔。右側三卡「本質：肺靜脈異常回流」「伴隨：可有右肺發育不良」「確認：CT／MR 追到引流終點」。下方「彎曲血管影是線索，不能只凭外形確診」。頁腳「簡化解剖示意｜內容待醫師覆核」。不寫真實CT，不給百分比。
```
