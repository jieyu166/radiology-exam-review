---
publish: false
subspecialty:
  - CV
  - CH
source_concept: pulmonary-embolism-acute-vs-chronic
source_concepts:
  - pulmonary-embolism-acute-vs-chronic
  - chronic-pulmonary-thromboembolism
source_sha256: 9a454e4906bee8f85de8905e64e0c28fc83b0c88655c4173ad74520424fec16a
status: image-generated-needs-physician-review
---

# Pulmonary embolism｜急性 vs 慢性影像線索

![[summary-graphics/images/remaining-chcv-pulmonary-embolism-acute-vs-chronic-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/pulmonary-embolism-acute-vs-chronic]]、[[concepts/chronic-pulmonary-thromboembolism]]

## 範圍與圖中文字

- 急性：中央或偏心充填缺損，管徑保留或擴大，可有右心負荷增加[^1]
- 慢性：偏心貼壁血栓＋webs／bands，狹窄、截斷或鈣化[^1]
- 慢性可伴馬賽克灌流、側枝與右心變化[^1]
- 慢性血栓徵象不等於確診CTEPH；急性亦可危及生命[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6039808/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7222268/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2020/2020-288]]
- [[questions/2022/2022-431]]

## 圖像讀回 QA

急性中央栓與慢性貼壁／web形態清楚。初稿誤加『造影』字樣，已編輯為『示意』；色彩代表組織而非CT灰階密度。不沿用原筆記『急性不造成肺高壓』的過度絕對表述。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
Use case scientific-educational. Landscape radiology comparison infographic white navy teal, Traditional Chinese. Title 'Pulmonary embolism｜急性 vs 慢性影像線索'. Two columns. LEFT '急性 Acute': simple isolated circular contrast-filled pulmonary artery cross-section with central dark clot surrounded by pale contrast, plus longitudinal vessel with intraluminal clot. Text '中央或偏心性充填缺損' ; '管徑可保留或擴大' ; '可有右心負荷增加'. RIGHT '慢性 Chronic': simple isolated vessel cutaway with eccentric wall-adherent organized thrombus and thin web/band traversing residual lumen; show irregular narrowed segment. Text '偏心貼壁血栓＋webs／bands' ; '血管狹窄、截斷或鈣化' ; '可伴馬賽克灌流、側枝與右心變化'. Bottom important caution '慢性血栓徵象不等於已確診 CTEPH' and '急性亦可危及生命；須整合臨床與血流動力學'. Footer '概念示意圖｜內容待醫師覆核'. Do not draw fake CT or whole-heart anatomy. Do not add angle measurement arrows, percentages, or claim acute disease cannot have hypertension. Clear large text and focused uncluttered diagrams.

Edit:
Edit only four small labels above the vessel drawings. In each of the four labels replace the word '造影' inside parentheses with '示意'. Thus left and right both read '肺動脈橫切面（示意）' and '肺動脈縱切面（示意）'. Preserve every other pixel, all diagrams and texts exactly. These are conceptual tissue drawings, not CT attenuation examples. Do not change any other words.
```
