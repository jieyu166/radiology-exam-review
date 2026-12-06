---
source_concept: hemochromatosis-mri
subspecialty:
  - ABD
status: image-generated-needs-physician-review
graphic_type: ddx
publish: false
source_sha256: a6d91b689a20a170a0327f16636ecde4e7f3f56b70b2f994d3f49cd62066734c
---

# 肝鐵過載：看訊號，也看分布

來源：[[concepts/hemochromatosis-mri]]

> [!warning] 待醫師覆核
> 圖稿僅涵蓋下列重點；原 concept 保留，研究及考題的原始疑義不會因產圖而解除。

## 圖中文字

- 鐵沉積可使 T2／T2* 訊號下降。[^1][^2]
- 原發性：偏實質細胞，肝、胰等可受累；脾相對保留。[^1][^2]
- 輸血相關續發性：肝、脾、骨髓可受累，嚴重時也可波及胰等實質器官。[^1][^2]
- 需核對 echo time；脂肪與鐵並存時，單看 in／opposed-phase 容易混淆。[^1][^2]

## 範圍與醫師核對

原 concept 含序列物理與定量，本圖只取疾病分布 DDx。不將 in-phase 一律等同較長 TE，也不把續發性鐵沉積限制為 RES。未納入 CT HU、R2* 校正或治療指引。

## 來源讀回（2026-09-07）

[^1]: İdilman İS et al. Different forms of iron accumulation in the liver on MRI. Diagn Interv Radiol. 2016;22:22–28. doi:10.5152/dir.2015.15094. https://pmc.ncbi.nlm.nih.gov/articles/PMC4712893/ （搜尋索引摘要、Hepatic iron overload 段與 Figure 1 讀回）。

[^2]: Quantification of Liver Iron with MRI: State of the Art and Remaining Challenges. https://pmc.ncbi.nlm.nih.gov/articles/PMC4308740/ （搜尋索引摘要與機轉段讀回）。

僅宣稱上列存取層級；未宣稱 STATdx／ClinicalKey 或其他五平台全文皆已核實。

## 關聯題目

- [[questions/2018/2018-018]]
- [[questions/2018/2018-019]]
- [[questions/2018/2018-020]]
- [[questions/2021/2021-018]]

## 圖面構圖與重製

Two equal columns of ISOLATED labelled organ icons, not spatial abdominal anatomy. Primary: dark liver, dark pancreas, pale spleen labelled相對保留. Secondary transfusion: dark liver, dark spleen, dark bone marrow icon; optional pancreas dotted outline labelled嚴重時可受累. Small top swatch says T2／T2* 訊號下降, navy darkness communicates lower signal. Bottom TE/fat coexistence warning. No T2* graph or timing values.

確切 imagegen prompt（內建工具）：`docs/reports/abd-summary-graphics/abd-hepatic-iron-overload-mri-prompt.txt`。

## Summary 圖

![[summary-graphics/images/abd-hepatic-iron-overload-mri-v1.png]]

圖面讀回：已讀回肝、胰、脾及骨髓的深淺配色；原發性脾相對保留與輸血相關嚴重時胰可受累均保留，echo time 注意事項可讀。
