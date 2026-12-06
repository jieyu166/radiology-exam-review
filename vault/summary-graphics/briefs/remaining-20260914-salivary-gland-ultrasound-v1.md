---
publish: false
status: image-generated-needs-physician-review
source_concept: salivary-gland-ultrasound
source_sha256: 5ddd14728b04c01047a868f340ade699697daddd20335694c51db37d38e959ae
generation_method: builtin-imagegen
date: 2026-09-14
---

# 唾液腺腫瘤 US：特徵會重疊

![[summary-graphics/images/remaining-20260914-salivary-gland-ultrasound-v1.png]]

來源概念：[[concepts/salivary-gland-ultrasound]]
圖片管理：[[summary-graphics/assets/asset-6b3067545e996fc8]]

> [!warning] 待醫師覆核
> AI 教學示意，非真實病例影像；本機圖稿尚未發布。請確認文字與圖示均符合教學用途。

## 來源與查證範圍

依原概念筆記腫瘤 US 特徵段；本輪已讀 [Bialek et al., RadioGraphics 2006，PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/16702452/)，DOI 10.1148/rg.263055024，查閱 2026-09-14。摘要支持 PA、Warthin、惡性腫瘤的比較及外觀重疊；未聲稱取得全文。

## 圖像讀回與限制

三欄文字清楚、示意標籤與待覆核標示均存在。生成器使用接近超音波的紋理，但不是實際病例；只做腫瘤比較，不涵蓋 Sjögren、感染或結石。惡性亦可呈良性外觀的限制已保留。

## 相關題目

- [[questions/2017/2017-217]]
- [[questions/2021/2021-050]]
- [[questions/2021/2021-051]]

## 生成提示詞

```text
Create a Traditional Chinese radiology educational summary infographic, landscape 16:9, white background navy headings teal accents, large legible text. Title「唾液腺腫瘤 US：特徵會重疊」. Three equal columns with simple gray schematic lesion drawings explicitly labeled「示意」, not patient scans. Left heading「Pleomorphic adenoma」, text「低回音、界清、可分葉」「可見後方聲增強」, draw oval mildly lobulated dark lesion with brighter region behind. Middle heading「Warthin tumor」, text「卵圓、界清、低回音」「可含無回音區；常富血流」, draw oval gray lesion with black cystic spaces plus small inset showing colored flow dots. Right heading「惡性警訊」, text「不規則、邊界模糊」「回音不均；也可能貌似良性」, draw irregular gray heterogeneous lesion without definite metastatic findings. Bottom strip exactly「良性外觀不能排除惡性；需整合臨床與必要的組織診斷。」 Footer exactly「教學示意圖｜待醫師覆核」. No extra claims or numbers or sources, no real patient identifiers. This diagram covers tumor comparison only, not all salivary disease.
```
