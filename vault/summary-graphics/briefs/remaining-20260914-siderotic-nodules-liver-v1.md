---
publish: false
status: image-generated-needs-physician-review
source_concept: siderotic-nodules-liver
source_sha256: ff55958ee425b1c48628cc5d6d37fd3e0b1300ab1c8f046b270fcd148c46e0ee
generation_method: builtin-imagegen
date: 2026-09-14
---

# 肝含鐵結節：先辨成分，再判性質

![[summary-graphics/images/remaining-20260914-siderotic-nodules-liver-v1.png]]

來源概念：[[concepts/siderotic-nodules-liver]]
圖片管理：[[summary-graphics/assets/asset-2872aa98a4a0d9fa]]

> [!warning] 待醫師覆核
> AI 教學示意，非真實病例影像；本機圖稿尚未發布。請確認文字與圖示均符合教學用途。

## 來源與查證範圍

原概念筆記及其引文；另查閱 [Curvo-Semedo et al., PubMed 摘要](https://pubmed.ncbi.nlm.nih.gov/19901085/)，2010;30(1):e38，DOI 10.1148/rg.e38。摘要支持 T2 低訊號的多種成分鑑別；未聲稱重新查讀全文。

## 圖像讀回與限制

圖中文字可讀；保留低訊號不能單獨定性的限制。生成器額外列出其他序列與肝病背景，需醫師確認；示意切面不能當作真實 MR 影像或序列對照。

## 相關題目

請由來源概念的考題區檢視。

## 生成提示詞

```text
Use case: scientific-educational. Create one polished Traditional Chinese radiology summary infographic, landscape 16:9, white background, navy title, teal accents, clear large typesetting, ample spacing. Title exactly「肝含鐵結節：先辨成分，再判性質」. Three horizontal numbered panels: 1「鐵沉積」 subtitle「可見於再生或不良增生結節」 with a simple stylized liver outline and tiny iron dots inside a magnified nodule, label Fe; 2「T2／T2* 訊號降低」 subtitle「GRE／T2* 可凸顯訊號減損」 show two clearly schematic gray liver cross section discs containing dark nodules, not real MR patient images, label「訊號示意」; 3「低訊號 ≠ 一定良性」 subtitle「整合其他序列與臨床背景」 with small checklist icons. Bottom wide caution strip exactly「T2 低訊號還可來自其他成分；不可單憑明暗定性。」 Footer exactly「教學示意圖｜待醫師覆核」. All Chinese Traditional only. Do not add numeric thresholds, treatment instructions, sources, logos, simulated patient identifiers, or cancer progression arrows. No implication every iron nodule becomes cancer. This is a conceptual medical education diagram, not diagnostic patient imagery.
```
