---
source_concept: mri-tissue-signal-t1-t2-basics
source_sha256: c50e830c71abc5bd16a28b2b2c09110ab1c33a0752346ee7947dcfed53be4d71
publish: false
review_status: needs-physician-review
name: MRI Tissue Signal Basics (T1/T2)
subspecialty:
  - Physics
---

# MRI Tissue Signal Basics (T1/T2)

原始概念：[[concepts/mri-tissue-signal-t1-t2-basics]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 亮之前，先問是T1還是T2加權

原基本SE情境：脂肪短T1、縱向回復較快，因此T1WI亮；水長T2、橫向衰減較慢，因此T2WI亮。2021-055答案A是bright；bright。這是兩個不同序列各自的比較，不表示任何影像的亮都等於脂肪或水。[^1][^2][^3]

## TR與TE選出不同的回復差異

原T1WI短TR短TE，水縱向回復慢、再次RF後可用訊號較少，所以純水／CSF暗；脂肪亮。T2WI長TR長TE，長TE保留不同T2衰減差異，水／含水病變較亮。脂肪比水同時短T1與短T2，但T2影像可中至亮，仍依序列。[^1][^2]

## T1高訊號不是脂肪的專屬

原T1高清單含fat、methemoglobin、Gd、melanin、slow-flow blood、proteinaceous fluid及calcium／copper／manganese／iron。原T1適於看釓增強，但先比較未增強影像，才知道是否原本就亮。[^1]

| 原組織 | T1 | T2／確認方向 |
|---|---|---|
| Fat | 亮 | 中至亮、脂抑可確認 |
| 水／CSF／單純囊液 | 暗 | 亮 |
| 亞急性methemoglobin | 亮 | 依期別 |
| 蛋白／黏液液體 | 原常亮 | 原常亮，但濃度與內容需限制 |

原多數病理含水增加使T2對找病灶敏感，但病灶特徵仍不能由含水一項決定。[^1][^2]

## 待核對：序列與濃度決定例外

短TR／TE與長TR／TE的簡表以原SE框架為主，不直接套所有GRE或抑制序列。蛋白性液體T2「常亮」及金屬／鈣一律T1高都需要濃度、化學形態與序列條件；原清單是可能原因，不是每種沉積的必然訊號。本次未逐項另查來源。

## 回顧

先辨加權與是否抑脂／增強，再用脂肪短T1、水長T2理解訊號；T1亮的非脂肪原因要靠多序列確認。[^1][^2]

## 原有參考來源（原樣保留）

[^1]: *T1 weighted image*. Radiopaedia.org rID 5852（DOI 10.53347/rID-5852；實際查證 accessed 2026-07-10）：T1WI 為短 TR、短 TE；**Fat quickly realigns its longitudinal magnetization with B0 and therefore appears bright on a T1 weighted image**；water 縱向磁化回復慢、RF 後橫向磁化少，故**低訊號、呈暗**；Summary：TR short、TE short、**fat bright、fluid dark**；T1 高訊號成因含 fat、methemoglobin、釓對比劑、melanin、slow-flowing blood、proteinaceous fluid、calcium/copper/manganese/iron。
[^2]: **Tier 1** Bitar R, Leung G, Perng R, et al. *MR Pulse Sequences: What Every Radiologist Wants to Know but Is Afraid to Ask.* RadioGraphics 2006;26(2):513–537（DOI 10.1148/rg.262055063；正文查證 accessed 2026-07-10）：**fat has a shorter T1 (recovers faster) and a shorter T2 than water, which has a relatively long T1 and T2**；**T2-weighted images … the fluid causes the affected areas to appear bright on T2-weighted images**（多數病理含水量升高故 T2 亮）；短 TR 產生 T1 對比、長 TE 產生 T2 對比。
[^3]: 【2021 官方詳解】(2021-055)：Fat appears bright on T1 weighted SE images, and fluids appear bright on T2 weighted images（答案 A：bright; bright）。

## 原有題目（原樣保留）

> [!question]- Fat appears ____ on T1 weighted SE images, and fluids appear ____ on T2 weighted images. (2021-055)
> **A（bright; bright）**——脂肪短 T1→T1WI 亮；水長 T2→T2WI 亮。故 fat 於 T1WI、fluid 於 T2WI 皆為 bright；其餘（bright;dark／dark;bright／dark;dark）皆與物理原理不符。[^1][^2][^3]

## 考題

```dataview
list from #交換 where contains(concepts, "mri-tissue-signal-t1-t2-basics")
```
