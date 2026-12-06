---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: elbow-ossification-centers
source_sha256: 6de590b4622a5b6887272b6b3682a04a0b52723e03f8330d7ebf8b4fbb3a34f3
generation_method: builtin-imagegen
---

# 兒童肘骨化中心：CRITOE

![[summary-graphics/images/batch20-20260914-elbow-ossification-centers-v1.png]]

來源與考題：[[concepts/elbow-ossification-centers]]
圖片管理：[[summary-graphics/assets/asset-2f01e93eafbdd779]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已移除初稿不可靠的骨化中心位置插圖；六個英文名稱、CRITOE 順序及近似年齡保留，僅作時序記憶。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 2019 交換考詳解；Dahnert Radiology Review Manual 7th ed., p. 35。
[^2]: **Tier 1** Goodwin SJ, Irwin LJ, Irwin GJ. *Gender differences in the order of appearance of elbow ossification centres*. Scott Med J 2019;64(1):2-9（據 PubMed，DOI [10.1177/0036933018812000](https://doi.org/10.1177/0036933018812000)；實際查證 accessed 2026-07-04）——回顧 421 例兒童肘部 X 光，證實多數符合 CRITOL 順序，但約四分之一（兩中心可見時）至三分之一（四中心可見時）出現例外，女童變異顯著較多；強調順序判讀優先且須認識正常變異以免誤判。原「官方/教科書」弱來源已由本次 DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「兒童肘骨化中心：CRITOE」. Six numbered horizontal cards with LARGE sequence C R I T O E and names Capitellum, Radial head, Internal epicondyle, Trochlea, Olecranon, External epicondyle. Below names ages「約 1、3、5、7、9、11 歲」 matched onepercard. Draw tiny generic bone development icons not incorrect anatomical map. Bottom「年齡為記憶近似值；依序檢查骨化中心的位置與完整性。」 Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
