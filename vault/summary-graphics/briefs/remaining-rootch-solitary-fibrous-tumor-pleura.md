---
publish: false
status: image-generated-needs-physician-review
source_concept: solitary-fibrous-tumor-pleura
source_sha256: d3a95695d7b2bbde421f0762ecbd4cff5a16bed518f8133105e3b966f5fbc400
---

# 肋膜孤立性纖維瘤 SFT

![[summary-graphics/images/remaining-rootch-solitary-fibrous-tumor-pleura-v1.png]]

> [!warning] 待醫師覆核
> 概念示意，非真實病例影像。

來源：[[concepts/solitary-fibrous-tumor-pleura]]

題目：原筆記未列固定題號，請由來源概念考題區檢視。

## 圖中文字與來源

- 局限界清肋膜腫塊；小者較均勻，大者可不均質。[^1]
- 膠原豐富區可 T2 低訊號，少數有 Doege–Potter 低血糖；另核對 https://pubmed.ncbi.nlm.nih.gov/11372615/。[^1]
- 影像不能可靠判定良惡性。[^1]

[^1]: 本輪 2026-09-09 核對 [肋膜孤立性纖維瘤 SFT 來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC3256431/)。

## 視覺 QA

局限肋膜腫塊位置清楚；已移除生成器自行加入的左右肺名稱。保留膠原區而非整個腫瘤一律 T2 低，待覆核頁腳清楚。

## 完整 imagegen prompt

```text
Traditional Chinese radiology infographic landscape16:9 white navy teal title「肋膜孤立性纖維瘤 SFT」. Left large isolated pale blue lung silhouette with SINGLE smooth oval gray mass attached to lateral pleural surface by broad base, clear boundary, grows inward into thorax, no diffuse pleural nodules. Label「局限、界清的肋膜腫塊」. Right three cards with simple icons exact「小者常較均勻；大者可不均質」「膠原豐富區可呈 T2 低訊號」「少數合併低血糖：Doege–Potter」. Bottom caution「影像無法可靠判定良惡性；須病理與風險評估」 footer「形態概念示意｜待醫師覆核」. Do not generate MR images, no numerical size cutoff, no imply all SFT T2 dark, no decorative slogans.
Edit:
Replace the small label below the lung「右肺（示意圖）」with「肋膜位置示意」. Keep all other content and anatomy exactly unchanged. Do not add left/right laterality labels.
```

- [ ] 醫學內容
- [ ] 圖像解剖與示意
- [ ] 是否需要此圖