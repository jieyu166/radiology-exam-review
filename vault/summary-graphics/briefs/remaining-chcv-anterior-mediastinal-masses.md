---
publish: false
subspecialty:
  - CH
source_concept: anterior-mediastinal-masses
source_concepts:
  - anterior-mediastinal-masses
  - anterior-mediastinum-masses
source_sha256: 082cc06b5efa1ef9855a86bcfba7fc4a1d873748bb1a122f9b7ea37f6ca20180
status: image-generated-needs-physician-review
---

# 前縱膈腫塊｜4T 常見鑑別

![[summary-graphics/images/remaining-chcv-anterior-mediastinal-masses-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/anterior-mediastinal-masses]]、[[concepts/anterior-mediastinum-masses]]

## 範圍與圖中文字

- Thymoma：前血管區軟組織腫塊，留意胸膜種植與鄰近侵犯[^1]
- Teratoma：脂肪＋液體＋鈣化混合成分[^1]
- Thyroid：追蹤與頸部甲狀腺連續性[^1]
- Lymphoma：多站淋巴結／融合腫塊，可包繞血管[^1]
- 先定位，再看脂肪、液體、鈣化與軟組織；4T 非完整清單[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10606219/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8794420/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2018/2018-028]]
- [[questions/2018/2018-416]]
- [[questions/2019/2019-518]]

## 圖像讀回 QA

四類分格清晰；甲狀腺延伸連續、畸胎瘤三種成分可辨識。圖僅涵蓋4T鑑別，不代表來源筆記另述心膈角所有疾病已涵蓋。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
Use case scientific-educational. Create a landscape radiology differential diagnosis concept infographic, white background navy heading teal accent, all Traditional Chinese. Title '前縱膈腫塊｜4T 常見鑑別'. Four equal columns with focused simple schematic each, not fake CT. Column1 'Thymoma｜胸腺瘤': solid lobulated mass icon, texts '前血管區軟組織腫塊' and '留意胸膜種植與鄰近侵犯'. Column2 'Teratoma｜畸胎瘤': sectioned mass containing yellow fat, fluid and white calcification, text '脂肪＋液體＋鈣化的混合成分'. Column3 'Thyroid｜胸骨後甲狀腺腫': neck thyroid connected continuously to substernal extension, text '追蹤與頸部甲狀腺的連續性'. Column4 'Lymphoma｜淋巴瘤': conglomerate lymph nodes surrounding vessel, text '多站淋巴結／融合腫塊' and '可包繞血管'. Bottom key line '先定位，再看脂肪、液體、鈣化與軟組織'. Small caution '4T 不是完整清單；影像線索不能單獨確診'. Footer '概念示意圖｜內容待醫師覆核'. No age thresholds, percentages, staging, treatment or logos. Keep easy-to-read text and precise separation of four cases.
```
