---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: appendix-anatomy
source_sha256: 4cc1be458b435314217e0ae1ef1eba03901bc48bd7c2ec7e01e51a8e28b72a0a
generation_method: builtin-imagegen
---

# 闌尾：找根部，也看位置變異

![[summary-graphics/images/batch40-20260924-appendix-anatomy-v1.png]]

來源與考題：[[concepts/appendix-anatomy]]
圖片管理：[[summary-graphics/assets/asset-ac550dacd85c7b9d]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

經兩輪修正，移除重複闌尾示意；讀回三條結腸帶匯聚、位置變異及 SMA 供血關係。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方 2017 詳解；Radiology: Specialty Board Review, GI Section Ch.48, Section 4 GI tract, p.378：闌尾位置retrocecal(65-70%)>pelvic(25-30%)>pre/post-ileal(5%);根部位於迴盲瓣下方2-3cm;血供來自SMA;具漿膜層覆蓋。
[^2]: *Neoplasms of the Appendix: Pictorial Review with Clinical and Pathologic Correlation.* RadioGraphics 2017;37:page 1060（2018 交換考題詳解 p.79 引用；Tier 1）。闌尾NET常<1cm；75%位於遠端、25%位於根部（可致闌尾炎，約40%合併急性闌尾炎）；典型呈avid強化而非弱強化；<1cm闌尾切除術、1-2cm具爭議、>2cm需右半結腸切除。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「闌尾：找根部，也看位置變異」. Content and visual specification: Three panels: taeniae coli as three ribbons converging to appendix base, labelled「結腸帶匯聚：找闌尾根部」; simple cecum and retrocecal appendix labelled「盲腸後位常見；位置可變」; abstract supply chain「SMA 系統 → 闌尾動脈」. No percentages, no artery detailed anatomy. Bottom「根部定位與末端走向分開辨識。」 Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
Edit this infographic to correct the identified error. Keep Traditional Chinese, 16:9 opaque white background, navy/teal style. Redesign three illustration areas as abstract relationship diagrams, no realistic organs. Left: exactly three separate ribbons converging into a single dot labelled 闌尾根部. Center: one simple cecum outline and ONLY ONE appendix behind it, no second anterior appendix. Right: delete detailed arterial anatomy; use two rounded boxes SMA 系統 → 闌尾動脈. Preserve title and core text. Footer exactly 教學示意圖｜待醫師覆核. Do not add extra claims.

Second edit:
Edit only the center panel: completely DELETE the pink cecum and both appendix shapes and all its labels. Replace with a plain teal location-pin icon and TWO text boxes: 闌尾位置可變 ; 盲腸後位常見. Do not draw any organ or intestine in center. Keep all other text, panels and footer unchanged. Opaque white background.
```
