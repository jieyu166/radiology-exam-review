---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: gre-hemorrhage-detection
source_sha256: 466506d874a0b7da008e4f17c050d15c36cefe5831444fab82cae2138ced46d7
generation_method: builtin-imagegen
---

# GRE：為何容易看見磁化率效應

![[summary-graphics/images/batch20-20260914-gre-hemorrhage-detection-v1.png]]

來源與考題：[[concepts/gre-hemorrhage-detection]]
圖片管理：[[summary-graphics/assets/asset-cef9e21f466dbe6a]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已刪除初稿錯誤的固定 90° RF 敘述，改為 RF 激發與梯度反轉；保留 blooming 與非血產物也可低訊號的限制。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方 2020 詳解；Ref: MRI in Practice, Ch.2, p.34（題目所引）——GRE 波序無 180° 重聚脈衝、對磁場不均勻（出血之順磁性代謝物）較敏感，偵測顱內出血優於 SE/TSE。此物理原理與下述一手來源一致。
[^2]: *Susceptibility weighted imaging*. Radiopaedia.org, rID-13858, DOI 10.53347/rID-13858（輔助來源）——SWI 為對「扭曲局部磁場之化合物」特別敏感之 MRI 序列，利於偵測**血產物、鈣化**；為 **3D 高解析、velocity-corrected gradient-echo** 序列，利用**相位 + 強度** + 後處理；順磁性化合物含 **deoxyhemoglobin、ferritin、hemosiderin**。
[^3]: **Tier 1（開放取用）** Chavhan GB, Babyn PS, Thomas B, Shroff MM, Haacke EM. *Principles, techniques, and applications of T2\*-based MR imaging and its special applications*. RadioGraphics 2009;29(5):1433-1449（據 PubMed，DOI [10.1148/rg.295095034](https://doi.org/10.1148/rg.295095034)，PMC2799958，實際查證 accessed 2026-07-03）——**T2\* relaxation ＝自旋-自旋弛豫＋磁場不均勻所致橫向磁化衰減，「僅見於 GRE」，因 SE 之 180° 脈衝消除磁場不均勻造成的橫向弛豫**；GRE 以低翻轉角/長 TE/長 TR 使影像偏 T2\* 加權；**T2\*-weighted GRE 用以顯示出血、鈣化、鐵沉積**；**SWI 利用相位＋T2\* 對比開發血/鐵/鈣之磁化率差異**；T2\* 基礎另用於灌注 MR、BOLD 功能性 MR、鐵過載影像。原「官方 2020 詳解（題目所引）」弱來源已由本 Tier 1 RadioGraphics 全文查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「GRE：為何容易看見磁化率效應」. Left sequence conceptual flow「GRE 無 180° RF 重聚」→「局部磁場不均」→「訊號減損與 blooming」. Right two simple dark dots normal size versus expanded apparent dark blooming, explicitly「外觀放大示意」. Bottom「低訊號不只來自血產物；需結合其他序列判讀。」 Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
