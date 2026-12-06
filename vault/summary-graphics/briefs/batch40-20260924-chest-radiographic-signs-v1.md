---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: chest-radiographic-signs
source_sha256: 3eb18c45cd1ae8ce2a92035c016b537a896b7f7655a7f828f1cb8eb4e514f0a0
generation_method: builtin-imagegen
---

# 胸片徵象：先問它在回答什麼

![[summary-graphics/images/batch40-20260924-chest-radiographic-signs-v1.png]]

來源與考題：[[concepts/chest-radiographic-signs]]
圖片管理：[[summary-graphics/assets/asset-b591dd5429e64990]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已修正 Luftsichel 與主動脈弓的關係，三徵象改採抽象圖示；讀回全部文字。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: Rosado-de-Christenson ML. *Diagnostic Imaging: Chest*, 2nd ed. Philadelphia PA: Lippincott Williams & Wilkins, 2012, p.71-83（2018 交換考題詳解 p.365 引用；Tier 2 教科書）。hilum convergence sign 區分擴大肺動脈 vs 縱膈腫塊（對應肺動脈擴大，非 sarcoidosis）；Luftsichel sign＝LUL collapse；cervicothoracic sign＝胸廓入口定位（intrathoracic goiter）；comet tail sign＝round atelectasis。
[^2]: **Tier 1** George PP, Irodi A, Nidugala Keshava S, Lamont AC. *'Felson Signs' revisited*. J Med Imaging Radiat Oncol 2013;58(1):64-74（據 PubMed，DOI [10.1111/1754-9485.12031](https://doi.org/10.1111/1754-9485.12031)；實際查證 accessed 2026-07-04）——以影像回顧 Felson《Chest Roentgenology》所載經典胸片徵象，逐一說明其成因、用途與鑑別診斷，並以 CT 對照佐證徵象之解剖基礎（涵蓋 Luftsichel、cervicothoracic sign、hilum convergence 等）。原「官方/教科書」弱來源已由本次 DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「胸片徵象：先問它在回答什麼」. Content and visual specification: Three separateillustratedcards「Hilum convergence：辨識血管會聚」「Luftsichel：左上葉塌陷線索」「Comet tail：圓形肺不張線索」. Use abstract convergence lines, crescent air icon, curvedtailintooval icon—not real Xrays. Bottom「徵象協助定位與推理；仍需合看完整影像。」 Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
Edit this infographic to correct the identified error. Keep Traditional Chinese, 16:9 opaque white background, navy/teal style. Replace all three panels with clean abstract icons and EXACT text only: Hilum convergence：肺血管朝肺門陰影會聚，支持血管性來源。 Luftsichel：左上葉塌陷時，左下葉上段可在主動脈弓旁形成新月透亮影。 Comet tail：血管／支氣管彎向圓形肺不張。 No realistic thorax or anatomical localization. Keep title and footer. Footer exactly 教學示意圖｜待醫師覆核. Do not add extra claims.
```
