---
publish: false
subspecialty:
  - CH
source_concept: pulmonary-sarcoidosis
source_concepts:
  - pulmonary-sarcoidosis
source_sha256: 1ee5ca2a538dcdcc3e5a1ae3e66562055e566ba15cfc3d1d22b43de2fc5ee67e
status: image-generated-needs-physician-review
---

# Pulmonary sarcoidosis｜肺類肉瘤病

![[summary-graphics/images/remaining-chcv-pulmonary-sarcoidosis-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/pulmonary-sarcoidosis]]

## 範圍與圖中文字

- 上中肺為主：perilymphatic 微結節[^1]
- 雙側肺門＋右氣管旁淋巴結腫大[^1]
- 沿支氣管血管束、胸膜下／葉間裂分布[^1]
- 影像須整合臨床與病理[^1]
- Scadding 分期依胸部 X 光；分期不等於必然依序進展[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC12038824/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10856519/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2016/2016-113]]

## 圖像讀回 QA

R/L 與右氣管旁淋巴结位置正確；初稿下肺結節過密且自加分期表，已編輯減少下肺結節，改為分期非必然依序進展。選定圖上中肺偏好更明確。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
Use case scientific-educational. Landscape radiology teaching infographic Traditional Chinese white navy teal. Title 'Pulmonary sarcoidosis｜肺類肉瘤病'. Large front-facing schematic of both lungs and trachea. Mark only bilateral hilar and RIGHT paratracheal nodes enlarged in gold; orient explicitly with small 'R' at viewer LEFT and 'L' at viewer RIGHT. Annotation '雙側肺門＋右氣管旁淋巴結腫大'. Draw fine nodules in upper/middle lungs following bronchovascular bundles and fissures, label '上中肺為主：perilymphatic 微結節'. Right magnified lung lobule panel show beadlike nodules along pleural border, septa and central bronchovascular bundle, labels '沿支氣管血管束' and '胸膜下／葉間裂'. Bottom two concise cards '影像須整合臨床與病理' and 'Scadding 分期依胸部 X 光'. Footer exactly '概念示意圖｜內容待醫師覆核'. No simulated CT, no assertion all nodules are reversible, no treatment recommendations. Readable uncluttered accurate anatomical schematic; labels must point to correct side.

Edit:
Edit this sarcoidosis infographic with only two changes. 1 Reduce nodule density in lower thirds of both lung drawings by about 80%, leaving upper and middle lung nodule density unchanged, so upper/middle predominance is clear. 2 In bottom-right Scadding panel, remove four-row stage I-IV table entirely. Retain panel heading 'Scadding 分期依胸部 X 光' and fill space below with only large text '分期不等於必然依序進展'. Preserve all other text, correct R/L anatomy, node positions, colors, and right lung-lobule schematic. No new medical claims.
```
