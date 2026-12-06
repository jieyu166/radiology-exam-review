---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: hepatic-hilum-anatomy
source_sha256: 398dbd1f6bbc575684c7a2569017573054abb376e56a66d98448dd228b4a0a12
generation_method: builtin-imagegen
---

# 肝門三合體：先分清三條管

![[summary-graphics/images/batch40-20260924-hepatic-hilum-anatomy-v1.png]]

來源與考題：[[concepts/hepatic-hilum-anatomy]]
圖片管理：[[summary-graphics/assets/asset-a0679baf56bb138e]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

讀回確認門靜脈較後、膽管與肝動脈較前，未將三者排成固定深度序列。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: Ahuja A. *Diagnostic Imaging: Ultrasound*. Salt Lake City, Utah: Amirsys; 2007. p 2-4（2018 交換考題詳解 p.178 引用；Tier 2 教科書）。肝門處由前至後排列順序為總膽管、肝動脈、主門脈。
[^2]: **Tier 1** Tirumani SH, Shanbhogue AKP, Vikram R, Prasad SR, Menias CO. *Imaging of the porta hepatis: spectrum of disease*. RadioGraphics 2014;34(1):73-92（據 PubMed，DOI [10.1148/rg.341125190](https://doi.org/10.1148/rg.341125190)；實際查證 accessed 2026-07-04）——肝門(porta hepatis)涵蓋 portal triad(main portal vein、common hepatic artery、common bile duct)及淋巴/神經/結締組織，走行於肝十二指腸韌帶內；US 為肝門血管與膽道病灶偵測之初始首選並能顯示解剖變異，CT/MRI 用於腫塊特徵化與鑑別。原「Amirsys 教科書」弱來源已由本次 DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「肝門三合體：先分清三條管」. Content and visual specification: Three cross-section circles arranged bile duct and artery anterior side-by-side, larger portal vein behind. label 前 on top 後 on bottom. Label「膽管」「肝動脈」「門靜脈：位於後方」. Bottom「以走向與 Doppler 確認，勿只靠單張相對位置。」 No rigid bile duct→artery→vein serial depth claim. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
