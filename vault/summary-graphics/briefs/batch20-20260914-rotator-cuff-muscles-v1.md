---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-14
source_concept: rotator-cuff-muscles
source_sha256: 23e6b03aaa0e77fe494b9eae18f6aadeaf39628e9150c95355786b6c623655d9
generation_method: builtin-imagegen
---

# 旋轉肌袖：SITS 四肌

![[summary-graphics/images/batch20-20260914-rotator-cuff-muscles-v1.png]]

來源與考題：[[concepts/rotator-cuff-muscles]]
圖片管理：[[summary-graphics/assets/asset-702748be4debc219]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

SITS 四肌及主要動作文字已讀回；生成器加入肌肉示意，比例與動作箭頭不作精確解剖或運動學依據。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: University of Michigan Medical School, musculoskeletal quiz（2018 交換考題詳解 p.268 引用；Tier 2/3 教學資源）。旋轉肌袖由supraspinatus、infraspinatus、teres minor、subscapularis(SITS)組成；deltoid、latissimus dorsi、pectoralis minor、teres major非旋轉肌袖成員。
[^2]: **Tier 1** Harrison AK, Flatow EL. *Subacromial Impingement Syndrome*. J Am Acad Orthop Surg 2011;19(11):701-708（據 PubMed，DOI [10.5435/00124635-201111000-00006](https://doi.org/10.5435/00124635-201111000-00006)；實際查證 accessed 2026-07-04）——旋轉肌袖病變為自肩峰下滑囊炎、肌腱病變至全層撕裂之連續光譜；肩峰下夾擠涉及外在壓迫與內在退化機轉；影像（X光、超音波、MRI）用於分層評估撕裂厚度與相關結構。原「University of Michigan quiz（Tier 2/3 教學資源）」弱來源已由本次 DOI Tier 1 查核升級。

## 精確生成提示詞

```text
Use case scientific-educational. Generate ONE polished Traditional Chinese radiology summary infographic, landscape 16:9, white background navy title teal accent, spacious readable text. All images pedagogical schematics not patient scans. Title「旋轉肌袖：SITS 四肌」. Four large cards S Supraspinatus「棘上肌｜外展起始」 I Infraspinatus「棘下肌｜外轉」 T Teres minor「小圓肌｜外轉」 S Subscapularis「肩胛下肌｜內轉」. Simple shoulder motion icons not anatomical attachment depiction. Bottom「小圓肌屬旋轉肌袖；大圓肌不屬於旋轉肌袖。」 Use ONLY the specified claims and labels, no invented findings thresholds therapy recommendations sources or logos. All Chinese Traditional. Footer exactly「教學示意圖｜待醫師覆核」. Ensure scientifically correct relationships and legible labels.
```
