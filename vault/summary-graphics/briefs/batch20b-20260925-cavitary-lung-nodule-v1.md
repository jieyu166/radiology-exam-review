---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: cavitary-lung-nodule
source_sha256: 01fda5d751b32f10f4c2ce9d391a82b0208029c4b27e98599ad6ef6bde1312f3
generation_method: builtin-imagegen
---

# 肺空洞｜形態、分布與情境

![[summary-graphics/images/batch20b-20260925-cavitary-lung-nodule-v1.png]]

來源筆記：[[concepts/cavitary-lung-nodule]]

圖片管理：[[summary-graphics/assets/asset-0824ccfffe7dc88c]]

相關題目：[[questions/2016/2016-111|2016-111]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

四類鑑別與壁厚限制文字可讀；模型有延伸臨床描述，請連同原筆記覆核，不能視為排他診斷。

## 內容取捨

省略不一致壁厚閾值；四類為常見線索而非排他診斷。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: *Pulmonary cavity*. Radiopaedia.org（實際查證 accessed 2026-06-17）：空洞＝厚/不規則壁、中央壞死經支氣管排出；鑑別含 **lung cancer（尤 squamous cell carcinoma）、cavitating metastases、granulomatosis with polyangiitis、rheumatoid nodules、septic pulmonary emboli（周邊/下肺、厚壁）**。
[^2]: *Pneumocystis pneumonia*. Radiopaedia.org（實際查證 accessed 2026-06-17）：典型瀰漫毛玻璃、可形成囊腔/pneumatocele；非以厚壁空洞結節為主要表現。
[^3]: *Differential Diagnosis of Cavitary Lung Lesions*（PMC6100641,**開放全文已讀** accessed 2026-06-28）：Woodring 壁厚——**＜7 mm 對良性高度特異、＞24 mm 對惡性**（薄壁癌存在,非絕對）;肺癌 10–15% 空洞、GPA ~25%、sarcoidosis ＜1%;膿瘍中-厚壁＋邊緣強化;TB 上葉＋satellite;NTM 小空洞 ＜2.5 cm;轉移以 SCC/adeno/sarcoma;強調需合併臨床判斷。
[^4]: *Pulmonary cavitary lesions: a captivating visual review*（PMC12433063,依搜尋摘要＋多來源交叉確認、未逐段讀全文 accessed 2026-06-28）＋ Radiopaedia *Pulmonary cavity*：壁厚 ≤4 mm 良性/≥15 mm 惡性、內壁不規則＋外緣凹陷偏惡性;單發(癌/膿瘍) vs 多發(轉移/septic emboli/GPA);上葉(癌/TB) vs 下肺周邊(septic emboli/轉移);feeding vessel(septic emboli)、air crescent(aspergilloma)、air-fluid level(膿瘍)、satellite/tree-in-bud(TB)。
[^5]: 2019 交換考詳解；Radiology Review Manual, 7th edition, page 278：胸部X光/CT見開洞與air-fluid levels之鑑別診斷；empyema合併氣液平面應聯想bronchopleural fistula。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「肺空洞｜形態、分布與情境」. Four illustrated lung cards:「不規則厚壁｜鱗狀細胞癌」「空洞伴液平面｜肺膿瘍」「上葉＋tree-in-bud｜結核」「多發周邊結節／空洞｜敗血性栓塞」. Footer takeaway「影像線索需整合臨床；壁厚不能單獨排除惡性」. Do not imply exclusive diagnoses.
```

## 修正提示詞

```text
無額外修正提示詞。
```
