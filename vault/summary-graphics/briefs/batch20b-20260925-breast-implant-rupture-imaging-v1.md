---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: breast-implant-rupture-imaging
source_sha256: 19e14b09baefe09f72155f1bdb20d086e22245c825bb48b665482708b0bdfaa1
generation_method: builtin-imagegen
---

# 矽膠植入物破裂｜囊內 vs 囊外

![[summary-graphics/images/batch20b-20260925-breast-implant-rupture-imaging-v1.png]]

來源筆記：[[concepts/breast-implant-rupture-imaging]]

圖片管理：[[summary-graphics/assets/asset-9e55b6ab3d06a58d]]

相關題目：[[questions/2019/2019-006|2019-006]]、[[questions/2020/2020-348|2020-348]]、[[questions/2021/2021-014|2021-014]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

囊內／囊外標示已讀回，仿真灰階圖已改繪圖；snowstorm 小圖為矽膠散落概念，不是實際聲學紋理。

## 內容取捨

省略發生比例與敏感度絕對敘述；示意圖不是實際超音波或 MRI。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: *Implant, Silicone* (Dx). STATdx, updated 01/27/26. Elsevier——**MR 對植入物完整性最準確，尤其腔內破裂（佔破裂約 80%）**；腔內＝外殼被纖維囊包住塌陷（US **stepladder、keyhole/subcapsular line**；MRI **linguine**）；腔外＝矽膠越囊入乳腺 ± 腋下（US **snowstorm 散射**、siliconoma/silicone granuloma；矽膠特異序列顯示囊外矽膠）；各模態可見 salad oil/droplet、water locules。原「官方 2019/2020 詳解／RadioGraphics 2017;37:366-382」弱來源已由此一手來源查核取代。
[^2]: **Radiopaedia（snippet/403）** *Breast implant rupture*. Radiopaedia.org（主文搜尋報 rID 13106 未進正文核;正文 403，搜尋摘要 accessed 2026-07-12）——linguine/stepladder/keyhole/teardrop＝腔內、snowstorm＝腔外;MRI 為偵測破裂最敏感、且區分腔內／腔外最準確。
[^3]: **Tier 1（citation 級）** Raj S, Karimova E, Fishman M, et al. *Imaging of Breast Implant-associated Complications and Pathologic Conditions*. RadioGraphics 2017（DOI 10.1148/rg.2017170025；citation 級，全文需登入 accessed 2026-07-12）。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「矽膠植入物破裂｜囊內 vs 囊外」. Two large abstract implant cutaway medical diagrams, no external breast or nude person. Intact fibrous capsule encloses collapsed shell on left; silicone escapes fibrous capsule on right. Text「囊內 Intracapsular」「矽膠仍在纖維囊內」「MRI：linguine」「US：stepladder」「囊外 Extracapsular」「矽膠超出纖維囊」「US：snowstorm」「MRI：囊外矽膠」. Bottom「正常 radial folds 勿誤判破裂」.
```

## 修正提示詞

```text
Keep layout and main implant illustrations. REMOVE all four circular grayscale imaging panels entirely; replace with simple colorful line diagrams on white backgrounds showing collapsed wavy shell, parallel shell lines, scattered silicone droplets, and extracapsular droplets respectively. They must be unmistakably drawn diagrams, not scans. Keep labels and footer.
```
