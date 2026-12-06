---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: visceral-artery-aneurysm
source_sha256: c367b9ffda7703043ebcc525fe1b3247fa0bc6f7ef0332d5e29863d178ecffcf
generation_method: builtin-imagegen
---

# 內臟動脈瘤｜先辨識血管性病灶

![[summary-graphics/images/batch20b-20260925-visceral-artery-aneurysm-v1.png]]

來源筆記：[[concepts/visceral-artery-aneurysm]]

圖片管理：[[summary-graphics/assets/asset-c025aad84ffe8861]]

相關題目：[[questions/2020/2020-205|2020-205]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

真與假性管壁、脾動脈位置已讀回；未包含處置大小門檻。

## 內容取捨

不使用來源不一致治療大小閾值；重點為血管性病灶辨識。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: **Tier 1** Zaheer A. *Visceral Aneurysms and Pseudoaneurysms*. STATdx（Gastrointestinal, Dx），last updated 2025-03-13. Elsevier（實際查證 accessed 2026-07-03，6 references）：真動脈瘤（全層擴張）vs 假性動脈瘤（非全層、胰酶壞死性動脈炎續發）；CTA 雙期為特徵化首選、傳統血管攝影為診斷＋栓塞標準參考；脾動脈瘤位遠端 2/3 分叉處、單發囊狀±鈣化；假性動脈瘤強化跟隨供血動脈、活動出血呈線/池/漩渦狀且靜脈期變大；DDx 富血管腫塊（pNET）誤切片→災難性出血；約 22% 急症表現、8–9% 死亡；治療以血管內栓塞優先。
[^2]: **Tier 1/2** *Splenic artery aneurysm*. Radiopaedia.org（實際查證 accessed 2026-07-03）：脾動脈瘤為最常見內臟動脈瘤（占內臟動脈瘤約 60–70%）、腹主動脈與髂動脈後第三常見腹內動脈瘤；女性 4:1 但破裂男性居多；>95% 無症狀；破裂風險隨肝移植/門脈高壓/懷孕上升；US 周邊鈣化印戒外觀（<3 cm 敏感度差）、CT 環狀鈣化＋不強化附壁血栓；破裂率約 6%、死亡率約 30%（懷孕第三孕期母 80%/胎 90%）；SVS 2020 指引：破裂、假性動脈瘤任何大小、育齡婦女任何大小、>2 cm 成長或有症狀者需處理，<3 cm 無症狀觀察追蹤。
[^3]: 官方 2020 詳解（中山，題目所引）；原引 *Visceral and Renal Artery Aneurysms: A Pictorial Essay on Endovascular Therapy*. RadioGraphics 2006;26(6):1687-1704（doi:10.1148/rg.266055732）——內臟動脈瘤部位分布（脾>肝>GDA/SMA）之經典來源，已由 [^1][^2] 一手來源查核並補強影像判讀與治療指引。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「內臟動脈瘤｜先辨識血管性病灶」. Main simplified splenic artery with saccular aneurysm and spleen. Two cutaways true aneurysm all wall layers expanded vs pseudoaneurysm wall defect contained sac. Text「脾動脈是常見部位」「真動脈瘤：全層管壁擴張」「假性動脈瘤：管壁破損後包覆血腫」「CTA：確認供血動脈、瘤腔與血栓」「胰周富血管病灶：先排除血管性病因」.
```

## 修正提示詞

```text
無額外修正提示詞。
```
