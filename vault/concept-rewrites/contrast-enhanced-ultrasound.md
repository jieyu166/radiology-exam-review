---
source_concept: contrast-enhanced-ultrasound
source_sha256: 07d93225c161e1f856ca19c311edaaa25a3e87c9aa7ceceb3201cca20a8578db
publish: false
review_status: needs-physician-review
name: Contrast-Enhanced Ultrasound (CEUS) & Microbubbles
subspecialty:
  - Physics
  - ABD
---

# Contrast-Enhanced Ultrasound (CEUS) & Microbubbles

原始概念：[[concepts/contrast-enhanced-ultrasound]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先理解微氣泡留在哪裡，才能理解 CEUS 的洗出

微氣泡約 1–10 μm，由氣體核心（全氟化碳或六氟化硫等）與脂質／蛋白外殼組成。原稿以純血池對比劑說明：不穿血管壁進入間質，所以血管期訊號主要反映血管內灌注，不能直接搬用細胞外 CT／MR 對比劑的時相標準。[^1]

## 第一步：訊號來自氣泡振盪，操作也會影響訊號

低 MI 讓微氣泡產生諧波訊號並維持即時連續觀察；高 MI 可破壞氣泡，使訊號提前消失。原稿列不經腎臟代謝、無腎毒性、無甲狀腺影響及游離輻射，可重複施打、對比解析度高，適合局灶肝病灶與即時灌注評估。[^1]

## 第二步：看 washout 時，同時記錄時間與程度

| 原稿病灶組別 | 典型 washout 模式 |
|---|---|
| Cholangiocarcinoma、轉移、淋巴瘤 | 較快且強，對照增強肝臟呈 dark punched-out |
| HCC | 較晚、較弱，像 faded 而非明顯暗洞 |
| Hemangioma、FNH、多數 adenoma | 持續增強、通常無 washout |
| Adenoma 例外 | 原稿約 30% 延遲期可弱 washout |

這解釋為何有無 washout 是重要起點，卻不是絕對良惡性開關。原稿以時間與程度連到 CEUS LI-RADS；實際分類條件仍需依所用系統。[^2]

## 第三步：先承認可見範圍，再談陰性結果

深部衰減與穿透不足、操作者依賴、單次著重一個病灶／區域，以及高 MI 破壞氣泡，皆限制判讀。原稿說不適合全身或大範圍同時評估；深部或多發病灶信心不足時，CT／MR 可補強。[^1]

## 回到原題：為何選 cholangiocarcinoma？

2018-186 比較明顯 portal venous／late phase washout：原稿候選中 cholangiocarcinoma 符合非肝細胞性惡性模式，hemangioma／FNH 屬持續增強組；abscess 不屬這張腫瘤分類表，不能只以同一表格推論其全部影像。[^2]

## 待核對：純血池與「washout 就惡性」的泛化

原稿開頭將全部 CEUS 訊號概括為純血池、全部 CT／MR 對比劑概括為進入間質；需依製劑及評估時期限定。原文「有 washout → 惡性、無 washout → 良性」與 adenoma 30% 例外不宜並列為絕對規則；數字及 LI-RADS 條件均未於本輪重新查證。[^1][^2]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 常見考點
> CEUS 用**微氣泡（純血池、不入間質）**;**無腎毒性/輻射/甲狀腺影響**;限制＝深部衰減、一次一病灶、操作者依賴、氣泡易破壞。[^1]

## 原有參考來源（原樣保留）

[^1]: *Microbubble contrast agents / Contrast-enhanced ultrasound*. Radiopaedia.org（實際查證 accessed 2026-06-19）＋ CEUS LI-RADS：微氣泡為純血池對比劑、不入間質;無腎毒性/輻射;限制含深部衰減、單病灶評估、操作者依賴、低 MI 成像避免破壞。
[^2]: *Contrast-enhanced US Approach to the Diagnosis of Focal Liver Masses.* RadioGraphics 2017;37:page 1391（2018 交換考題詳解 p.78 引用；Tier 1）。Washout 為區分惡性/良性之最重要特徵；非肝細胞性惡性（cholangiocarcinoma等）快速強烈washout呈暗色打洞；HCC washout較弱呈褪色；良性病灶持續強化，惟約30% adenoma延遲期可弱washout。

## 考題

```dataview
list from #交換 where contains(concepts, "contrast-enhanced-ultrasound")
```
