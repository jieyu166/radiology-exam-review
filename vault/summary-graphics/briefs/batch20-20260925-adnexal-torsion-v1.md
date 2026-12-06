---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: adnexal-torsion
source_sha256: f9256fe8f4f968a7e26937c84f6d156b29add69d0e10d5e958ab57c6d34c27ba
generation_method: builtin-imagegen
---

# 附件扭轉｜有血流也不能排除

![[summary-graphics/images/batch20-20260925-adnexal-torsion-v1.png]]

來源筆記：[[concepts/adnexal-torsion]]

圖片管理：[[summary-graphics/assets/asset-373e950c410768e9]]

相關題目：[[questions/2020/2020-245|2020-245]]、[[questions/2021/2021-196|2021-196]]、[[questions/2021/2021-355|2021-355]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已讀回扭轉血管蒂、周邊濾泡及保留血流不能排除之提醒；機轉順序為簡化示意。

## 內容取捨

不使用盛行率、腫塊大小門檻或以靜脈血流保證存活性。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: *Adnexal/Ovarian Torsion* (Dx). STATdx, updated 06/24/21. Elsevier——機轉（繞血管蒂旋轉→靜脈鬱血→梗塞）；lead point 多良性（**生理性/黃體囊腫最常見、次為 dermoid**，惡性少見）；US 徵象（**卵巢腫大 >4 cm/>20 cm³、異質水腫基質、周邊濾泡**）；**whirlpool sign 最特異但 <1/3 可見**；**Doppler 靜脈先受影響、動脈因雙重供血可保留、有靜脈血流示存活**。原「官方 2020 詳解／Diagnostic Imaging: Gynecology」弱來源已由此一手來源查核取代（5-10 cm 風險最高、右>左 3:2）。
[^2]: Sintim-Damoa A, Majmudar AS, Cohen HL, Parvey LS. *Pediatric Ovarian Torsion: Spectrum of Imaging Findings.* RadioGraphics 2017;37(6):1892-1908（DOI 10.1148/rg.2017170026，PMID 29019757；摘要 accessed 2026-07-12）——兒科扭轉核心＝卵巢不對稱增大、濾泡周邊化、卵巢移位至中線；周產期特徵＝囊性腫塊含液-屑液平面。
[^3]: *Ovarian torsion*（case rID 11723 等）. Radiopaedia.org（搜尋摘要 accessed 2026-07-12；article rID 未取得(正文403)）——卵巢腫大＋周邊移位濾泡為最一致所見；whirlpool sign 最確定但僅 <1/3 可見；**都卜勒有血流不能排除扭轉**；右側較常見。

## 精確生成提示詞

```text
Use case: scientific-educational. Create ONE polished landscape 16:9 medical Summary infographic for a Traditional Chinese radiology Obsidian vault. White background, navy/teal headings, restrained coral pathological highlights, large crisp Traditional Chinese typography with English medical labels. Attractive anatomically meaningful illustrations occupy at least half; concise text panels. It is a teaching SCHEMATIC, NOT a real scan or diagnosis. No invented facts, statistics, references or extra text. All labels exactly as supplied; no numbered citations. Include small but clearly readable footer verbatim: 「教學示意｜待醫師覆核」. Title verbatim: 附件扭轉｜有血流也不能排除. Composition: Central ovary with swollen stroma and peripheral follicles, pedicle twisting as whirlpool (do not twist fallopian fimbriae alone). Small sequence showing venous congestion→edema→ischemia. Doppler icon not real scan.. Text verbatim (one phrase per panel; bars separate labels): 扭轉血管蒂 → 靜脈／淋巴回流受阻|卵巢腫大、周邊排列濾泡|Whirlpool sign：扭轉的血管蒂|進一步可出血、缺血|Doppler 仍有血流，不能排除扭轉. Use only clearly drawn vector-like anatomical illustration, absolutely no photorealistic synthetic CT/MRI/US scans. No extra anatomical labels.
```

## 修正提示詞

```text
無額外修正提示詞。
```
