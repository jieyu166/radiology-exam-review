---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: cardiac-ct-contrast-injection
source_sha256: 8bcbb4af7c41bf478857bf6b9c9e17c1b1da29947d5afb58440a03e21f72ded1
generation_method: builtin-imagegen
---

# 心臟 CT 注射：團注與計時

![[summary-graphics/images/batch40-20260924-cardiac-ct-contrast-injection-v1.png]]

來源與考題：[[concepts/cardiac-ct-contrast-injection]]
圖片管理：[[summary-graphics/assets/asset-54bd6fb5a91311b0]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已移除不正確的注射解剖路徑，改成靜脈圖示與先對比劑後食鹽水順序。計時曲線僅為概念，非觸發數值方案。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方 2017 詳解；Desai MY, Schoenhagen P (eds). Cardiac Computed Tomography: Problem-Based Learning, 2011, p.20：心臟 CT 對比劑注射典型流速約 4-7 cc/秒;配合 saline chaser 與 bolus tracking/test bolus 計時。
[^2]: Moore C, et al. *Coronary CT angiography (protocol)*. Radiopaedia, rID-88070, DOI 10.53347/rID-88070（輔助來源）——**高碘濃度對比劑（270-400 mg I/mL）、三相注射常 50-70 mL @ 5-7 mL/s + saline chaser、以升主動脈 bolus tracking 或 test bolus（10-20 mL @ 5-6 mL/s）計時**——佐證 4-7 cc/s 流速、生理食鹽水追注與計時法。
[^3]: **Tier 1** Bae KT. *Intravenous contrast medium administration and scan timing at CT: considerations and approaches*. Radiology 2010;256(1):32-61（據 PubMed，DOI [10.1148/radiol.10090908](https://doi.org/10.1148/radiol.10090908)；Review；實際查證 accessed 2026-07-04）——CT 對比劑注射與掃描計時之權威綜述：**血管/實質峰值強化由碘輸入率（流速×碘濃度）與病人心輸出量決定；因對比到達時間個別差異大須以 bolus tracking 或 test bolus 計時；saline chaser 推進團注、提升碘利用並減少 SVC/右心條紋偽影；低 kVp 提升碘對比可減量；對比劑用量/流速須依體重/心輸出量/kVp/掃描時間個別化**。佐證冠脈 CTA 高流速（4-7 mL/s）、計時法、saline chaser 與個別化之物理與生理基礎。原「官方/Radiopaedia」弱來源已由本次 Radiology DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「心臟 CT 注射：團注與計時」. Content and visual specification: Three icons panels「對比劑團注」「Saline chaser：推進團注、減少殘留高濃度影」「Bolus tracking／Test bolus：配合掃描時機」. Bottom「用量、流速與計時依體型及掃描條件調整。」No dosage, flowrate, medicationadvice. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
Edit this infographic to correct the identified error. Keep Traditional Chinese, 16:9 opaque white background, navy/teal style. Remove all detailed torso/heart/injection-route anatomy. First panel simple contrast vial → generic vein icon. Saline panel use two sequential boxes 對比劑 → 食鹽水追注 with no cross-section or fluid direction drawing. Bolus tracking graph y axis label CT 值. Preserve title and remaining text. Footer exactly 教學示意圖｜待醫師覆核. Do not add extra claims.
```
