---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: uvc-catheter-route
source_sha256: b95f6b74de5cf6461beebb00ef23c0bfe5eed1c0f2883d2c439cc024e5ca37b9
generation_method: builtin-imagegen
---

# UVC：經靜脈導管到腔靜脈交界

![[summary-graphics/images/batch40-20260923-uvc-catheter-route-v1.png]]

來源與考題：[[concepts/uvc-catheter-route]]
圖片管理：[[summary-graphics/assets/asset-793d70d62a24caec]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

UVC 臍靜脈→portal sinus→靜脈導管→IVC→IVC-RA 交界；避免門脈分支及深入右心房。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 2019 交換考詳解。
[^2]: **Tier 1** Hoellering AB, Koorts PJ, Cartwright DW, Davies MW. *Determination of umbilical venous catheter tip position with radiograph*. Pediatr Crit Care Med 2014;15(1):56-61（據 PubMed，DOI [10.1097/PCC.0b013e31829f5efa](https://doi.org/10.1097/PCC.0b013e31829f5efa)；實際查證 accessed 2026-07-04）——以超音波為對照比較 X 光判讀 UVC tip 之兩法：心影法(敏感度 86%/特異度 94%)優於椎體法(61%/74%)；最佳 tip 目標區僅約一個 T8 椎體高度，且導管常見錯位、超音波可快速確認。原「官方 2019 詳解」弱來源已由本次 DOI Tier 1 查核升級。
[^3]: *Umbilical venous catheters*. Radiopaedia.org（rID 12985，DOI [10.53347/rID-12985](https://doi.org/10.53347/rID-12985)；last revised 3 Apr 2025；經奇美 proxy 實際查證 accessed 2026-07-10）：UVC 自臍部直接上行、相對偏前，經 umbilical vein → ductus venosus → hepatic vein/IVC，tip 應位於 IVC 與 RA 交界；「wrong turn」指抵達 left portal vein 卻未續入 ductus venosus 而停於門脈（有門脈栓塞風險）；過長則可入 RA→SVC/RV，或經 PFO/ASD 入 LA→肺靜脈/LV。文中明列臍動脈導管(UAC)初始向尾側入左右髂動脈，與 UVC 直接上行相對照。
[^4]: **Tier 1** Orscheln ES, Merrow AC Jr. *Umbilical Catheter Positions and Complications*. STATdx（Pediatrics, Dx, updated 10/27/21）Elsevier（經奇美 proxy 實際查證 accessed 2026-07-10）：UVC 正常路徑 umbilical vein → umbilical recess → cross left portal vein → ductus venosus → middle/left hepatic vein → IVC → RA，tip 最佳位於 IVC-RA junction（至/略高於橫膈，多建議 T8-T9）；全程不經髂靜脈。UVC 錯位分類：Low（umbilical vein/recess）、High（RA、SVC、RV、經 PFO 入 LA/肺靜脈）、Wrong vessel（門脈分支/主幹、脾靜脈、SMV）。並強調首次置放 >50% 位置不正確、超音波為確認 UVC 位置與併發症最可靠工具。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「UVC：經靜脈導管到腔靜脈交界」. Five connectednodes「臍靜脈」→「Portal sinus」→「靜脈導管」→「IVC」→「IVC–RA 交界」. Onlyabstractvesselpipeline no anatomy. Sidecard「避免誤入門靜脈分支」. Bottom「理想尖端在交界處；此圖不表示應深入右心房。」 No vertebrallevels.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
