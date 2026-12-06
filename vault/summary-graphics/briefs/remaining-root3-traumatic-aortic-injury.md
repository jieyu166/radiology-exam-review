---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - CV
source_concept: traumatic-aortic-injury
source_sha256: ad16c86b4ca42e5ea989af609f9510f5a3c9ba9d9beb6561862950ff2f7132a5
---

# 外傷性主動脈損傷：機轉到CTA

![[summary-graphics/images/remaining-root3-traumatic-aortic-injury-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅存本機。

來源概念：[[concepts/traumatic-aortic-injury]]

相關題目：[[questions/2018/2018-440]]、[[questions/2022/2022-352]]

## 圖中文字、查證與範圍

只畫懷疑與影像檢查重點，省略分級處置、藥物及血壓目標；正常胸片不能排除由直接文獻確認。

本輪 2026-09-09 已核對：[公開文章或摘要](https://pmc.ncbi.nlm.nih.gov/articles/PMC6434345/)。僅使用可讀內容；原文所載訂閱來源的先前查證不等同本輪重新登入。

## 視覺 QA

不以正常胸片作排除；圖僅呈檢查線索非完整創傷處置。

## 精確 imagegen prompt

```text
Create polished Traditional Chinese radiology educational infographic, landscape 16:9, white background, navy headings, teal/coral accents, crisp flat medical illustration, large legible text. Only requested content, no extra claims. Footer exact「教學概念圖｜待醫師覆核」. Title「外傷性主動脈損傷：機轉到 CTA」. Three left-to-right cards linked by arrows. First card title「高能量減速傷」minimal car and braking icon, no injured people or gore; text「受傷機轉＋整體臨床評估」. Second card title「胸片提供間接線索」simple CXR DOCUMENT icon, not a fake clinical scan; three text lines「縱膈增寬」「主動脈輪廓異常」「正常胸片不能排除」last highlighted coral. Third card title「懷疑時以 CTA 評估」CT scanner icon; text「特別檢視主動脈峽部」「找內膜瓣、假性動脈瘤與血腫」. Bottom exact「不應只以胸痛或胸片是否異常決定是否懷疑」. Footer supplement「影像評估概念，非完整創傷處置流程」. No grading, numeric sensitivity, blood pressure target or automatic treatment.
```

## 醫師覆核

- [ ] 文字與醫學內容
- [ ] 圖像位置與箭頭
- [ ] 此圖是否適合保留／與相關概念共用
