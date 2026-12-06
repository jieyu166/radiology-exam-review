---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: microscopic-fat-tumors
source_sha256: 682dcfbfaa111c505df323f9d243c19b6bd7b05d1e04ca105da7922857fb4b31
generation_method: builtin-imagegen
---

# 含脂病灶：微觀與巨觀怎麼看

![[summary-graphics/images/batch40-20260923-microscopic-fat-tumors-v1.png]]

來源與考題：[[concepts/microscopic-fat-tumors]]
圖片管理：[[summary-graphics/assets/asset-490513dd7879642a]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

微觀脂水混合反相位下降與巨觀脂抑制下降分開；含脂不等同良性。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: RadioGraphics 2016;36:718；Schieda N et al. Update on CT and MRI of Adrenal Nodules. AJR 2017;208:1206-1217.
[^2]: *Hepatic angiomyolipoma*. Radiopaedia.org rID 17271（DOI 10.53347/rID-17271；實際查證 accessed 2026-07-10）：依脂肪量分 mixed／lipomatous（>70% fat）／myomatous（<10%）／angiomatous；MRI **呈脂肪樣高訊號於 T1 與 T2、脂肪抑制後掉訊號**；偵測 lipid-poor AML 少量脂肪可用 **chemical shift（in-phase/out-of-phase）**——poor lipid-content 者**於 out-of-phase 掉訊號**；動脈期血管成分強化。
[^3]: **Tier 1** Prasad SR, Wang H, Rosas H, et al. *Fat-containing Lesions of the Liver: Radiologic-Pathologic Correlation.* RadioGraphics 2005;25(2):321–331（DOI 10.1148/rg.252045083；正文查證 accessed 2026-07-10）：AML 依脂肪量分類，**lipomatous ≥70% fat**；**AML 常高脂肪含量、T1 高訊號、脂肪抑制影像顯著掉訊號**；chemical shift 之 opposed-phase 於水脂並存 voxel 產生相位抵消而掉訊號；**MR imaging is the most specific imaging technique for demonstration of both microscopic and macroscopic fat**；HCC 含脂時 T1 高訊號、chemical shift 掉訊號。（正常肝/脾/胰臟之相對 T1/T2 訊號為腹部 MR 基礎判讀通則。）

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「含脂病灶：微觀與巨觀怎麼看」. Two abstract voxels. Mixedyellowfatbluewater「微觀脂：化學位移成對比較」 with IPbrightOOPdarkerchips; all yellowfat「巨觀脂：合看脂肪抑制影像」. Bottom「含脂肪是成分線索，不能單獨決定腫瘤良惡性。」. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
