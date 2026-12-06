---
publish: false
status: image-generated-needs-physician-review
source_concept: sclerosing-pneumocytoma
source_sha256: 1332037aa26a89a57a793d088327b923bced35935eeaadcd69174871f122fde6
---

# Sclerosing pneumocytoma

![[summary-graphics/images/remaining-rootch-sclerosing-pneumocytoma-v1.png]]

> [!warning] 待醫師覆核
> 概念示意，非真實病例影像。

來源：[[concepts/sclerosing-pneumocytoma]]

題目：原筆記未列固定題號，請由來源概念考題區檢視。

## 圖中文字與來源

- 常見界清圓形肺結節，可明顯且不均勻強化，多見中年女性。[^1]
- 影像與其他腫瘤重疊，界清不單獨確診。[^1]

[^1]: 本輪 2026-09-09 核對 [Sclerosing pneumocytoma 來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC10505615/)。

## 視覺 QA

初版加入假 CT 背景已移除；選版為同形圓盤強化顏色示意。未沿用原筆記不規則必不屬此病的絕對說法。

## 完整 imagegen prompt

```text
Traditional Chinese radiology infographic landscape16:9 white navy teal title「Sclerosing pneumocytoma」 subtitle「肺硬化性肺細胞瘤」. Left simple pale lung silhouette with ONE well-circumscribed ROUND solid orange nodule. Magnified nodule inset split side by side labelled「平掃概念」「強化概念」same round nodule first muted tan, second bright orange with patchy shading. Caption「常見界清圓形結節，可明顯強化」. Right cards exact「常見於中年女性」「強化可均勻或不均勻」「影像仍可能與其他肺腫瘤重疊」. Bottom caution「圓、界清不能單獨確診；仍需病理與完整評估」 footer「訊號與形態概念示意，非真實 CT｜待醫師覆核」. No irregularity absolute exclusions no guaranteed benign by imaging no decorative slogans.
Edit:
Replace BOTH central CT-like panel backgrounds with completely plain WHITE, no tissue texture, no gray noise, no ribs, no vessels. Keep ONLY a simple flat TAN disk in the left panel and a simple flat ORANGE disk with muted orange patches in the right panel, identical size. These are color-coded enhancement concept symbols, never pretend CT images. Preserve titles and all text/footer. No other edits.
```

- [ ] 醫學內容
- [ ] 圖像解剖與示意
- [ ] 是否需要此圖