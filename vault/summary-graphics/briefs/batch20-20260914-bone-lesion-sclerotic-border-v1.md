---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: bone-lesion-sclerotic-border
source_sha256: 6d74bda6f6c7dfd7a3f39c6d6581971f94be018b0bb51c39e8395fa1ef741f69
generation_method: builtin-imagegen
---

# 骨病灶硬化緣：線索不是定論

![[summary-graphics/images/batch20-20260914-bone-lesion-sclerotic-border-v1.png]]

來源與考題：[[concepts/bone-lesion-sclerotic-border]]
圖片管理：[[summary-graphics/assets/asset-fc707ae58f9f4184]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

硬化緣對照及不可單憑邊緣定性的提醒可讀；不是所有病灶的完整鑑別表。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方 2020 詳解（題目所引，Systematic Approach to Musculoskeletal Benign Tumors, 2017）——通常缺硬化緣（短管骨內生軟骨瘤、GCT、棕色瘤、Paget 溶骨期、急性骨髓炎）；通常有硬化緣（ABC、良性 FHT、骨膿瘍、軟骨母細胞瘤、CMF、表皮樣囊腫、FCD、纖維性發育不良、骨內神經節、髓內骨梗塞、NOF、骨母細胞瘤、骨纖維性發育不良、骨膜軟骨瘤、單純骨囊腫）。與 [^3] STATdx 一致。
[^2]: *Giant cell tumor of bone*. Radiopaedia.org, rID-1385, DOI 10.53347/rID-1385（輔助來源）——GCT 溶骨、偏心、well-defined non-sclerotic margin（<5% 可有些許硬化）、narrow zone of transition、usually no surrounding sclerosis 80-85%；epiphysis 延伸至 subchondral（84-99% 距關節面 1 cm 內）、生長板閉合、皮質變薄/膨脹/穿破。
[^3]: **Tier 1** Petersilge CA, Bernard SA, Roberts CC. *Solitary Geographic Lytic Lesion*（Musculoskeletal, DDx）. STATdx, Elsevier, updated 09/10/24（實際查證 accessed 2026-07-03）——地圖狀溶骨病灶鑑別要素＝年齡、位置（骨骺/幹骺/骨幹、中央/偏心）、**硬化 vs 非硬化緣**；**GCT＝metaepiphyseal 偏心達 subchondral、缺硬化緣為關鍵特徵（90%）、無內部鈣化**；缺硬化緣（enchondroma 中央、plasmacytoma、chondrosarcoma、LCH、brown tumor、conventional osteosarcoma、Paget V 形非硬化緣、hemophilia pseudotumor）vs 有（薄）硬化緣（NOF、ABC、chondroblastoma、單純骨囊腫、纖維性發育不良、Brodie 膿瘍、CMF、amyloid、adamantinoma 部分）。原「官方/Radiopaedia」弱來源已由本次 STATdx Tier 1 查核升級。
[^4]: *Lodwick classification of lytic bone lesions*. Radiopaedia.org, rID-33206, DOI [10.53347/rID-33206](https://doi.org/10.53347/rID-33206)（accessed 2026-07-10）——描述溶骨病灶邊界之系統，數字愈高愈侵襲：**type 1 geographic（1A 薄硬化緣、1B 清楚非硬化、1C 模糊邊界）、type 2 moth-eaten、type 3 permeative**；type 1A 為惰性緩生（如單純骨囊腫）；佐證窄／地圖狀邊界＝非侵襲、moth-eaten／permeative＝侵襲。
[^5]: *Periosteal reaction*. Radiopaedia.org（Henry Knipe 等，last revised 2024-12-21；accessed 2026-07-10）——**periosteal reaction 為建議正式名，periostitis/periosteitis 同義**；分 **benign（低度慢性刺激→皮質厚而波浪狀/均勻，見骨折癒合、緩生腫瘤）** 與 **aggressive（快速刺激→lamellated、amorphous、sunburst 樣；亦見感染、LCH、ABC、骨樣骨瘤、外傷）**。佐證侵襲型骨膜反應為侵襲性徵象、實心均勻型為非侵襲。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「骨病灶硬化緣：線索不是定論」. Two stylized bone longitudinal sections: eccentric lucent lesion narrow sclerotic rim labelled「可有硬化緣：NOF、Brodie 膿瘍」; metaepiphyseal lucent lesion reaching articular subchondral region no rim labelled「常缺硬化緣：巨細胞瘤」. Bottom checklist「合看年齡、位置、過渡帶與其他侵襲性徵象」. Do not label rim benign or malignant. Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
