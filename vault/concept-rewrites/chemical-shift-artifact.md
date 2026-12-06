---
name: MRI Chemical Shift Artifact
subspecialty:
  - NR
  - ABD
source_concept: "[[concepts/chemical-shift-artifact]]"
source_sha256: 5cda01ef897f46ed22b6ca5819610bd1b1c41a3de6154510893c6ee054040fcf
publish: false
review_status: needs-physician-review
---

# MRI Chemical Shift Artifact

原始筆記：[[concepts/chemical-shift-artifact]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用，未逐項重新查證。來源中的查閱日期與「已讀」紀錄屬原稿紀錄，不代表本輪查證。原稿疑義另列；題目與圖片保留原樣。



## 先區分「位置錯了」與「訊號相消」

脂水共振頻率差約 **3.5 ppm**，隨場強增加；原稿列1.5T約 **225 Hz**（另一教學值220 Hz）、3T約 **450 Hz**。同一個差異產生兩種外觀：Type1沿編碼軸錯位，Type2是同voxel脂水反相相消。先辨外觀，再談病灶內脂肪與鐵。[^2][^3]

| 類型 | 原稿機轉與外觀 | 利用與調整 |
|---|---|---|
| Type1 misregistration | 脂肪沿頻率編碼錯位，脂水介面一側黑帶、對側白帶；各序列可見，原稱SE為主且常不明顯 | 標示腎／腎上腺／後腹腔邊界；高場或低接收頻寬加重，增頻寬、降場強可減輕，改編碼方向可移動假影 |
| Type2 India ink | Opposed-phase GRE的脂水界面voxel相消，黑線各邊勾邊，不限頻率軸 | 幫辨器官邊界及確認OOP，回IP消失；不能當病灶或鈣化 |

Type1原數字例：**32 kHz／256=125 Hz/pixel**，脂水差220 Hz約位移 **1.8 pixels**。原稿Type2稱「脂水並存就抵消為零、與脂肪量無關」，完整相消的量比條件有物理疑義，保留待核對；不能因有兩成分就保證總訊號零。[^2][^3][^4][^5]

## 病灶整體變暗，與邊緣黑線不同

腎上腺腺瘤、脂肪肝及含脂病灶，OOP相對IP內部signal drop反映voxel內微觀／細胞內脂與水共存；同機轉在邊界則形成India ink。小腺瘤的周邊脂肪partial volume可使判讀複雜、掉落輕微，原稿建議早採OOP TE減少T2*干擾。[^1][^2]

純脂肪缺水，OOP不會因脂水相消而完全消失；沒有drop也不排除脂肪。原例包括adrenal myelolipoma、Modic2 endplate與放療後脂肪骨髓，需合fat-sat／non-fat-sat，不把邊緣線當作內部脂質定量。[^1][^3]

原題[[questions/2016/2016-092]]選B正是「純脂肪OOP完全失訊號」錯誤；Type2在OOP、India ink環繞與hemosiderosis相反表現是其餘原考點。[^1]

## 鐵與Dixon要另看技術條件

原配對中IP TE較長，肝脾hemosiderosis／含鐵沉積因T2*使IP更暗，OOP看起來更亮，和脂肪方向相反。這依實際TE先後，不是只看影像名稱就保證。[^1][^6]

Dixon相位誤差可有fat-water swap；渦電流可使脂訊號滲入水或相反，漸進不良抑制，原稱現代三點法可大幅改善。這些與脂水界面抵消不同，也別混同磁感受性黑線、流動或截斷假影。[^3][^5]

## 原稿的腎上腺應用與限制

原題[[questions/2017/2017-329]]以GRE T1 IP/OOP偵測微觀脂，有助adrenocortical adenoma鑑別。原文另稱pheochromocytoma不含脂、無OOP drop而顯著強化；adrenal cyst屍檢罕見 **0.064–0.018%**，非 **3–5%**。前者絕對語氣及後者倒序範圍需回原文核對，原題與數字不改。[^7]

## 磁化率假影的TE問題

原題[[questions/2018/2018-153]]另談susceptibility，原近似關係 **size ∝ Δsusceptibility × B0 × TE / bandwidth**，TE越長假影越大，不是短TE更大。原稿減輕方法完整保留：短TE、FSE取代GRE、提高梯度強度、避免窄頻寬、薄層、平行成像；改頻率／相位編碼只改形狀，不消除。此概略式需依假影型態與參數條件解讀。[^6]

## 回顧

黑白一對沿頻率軸，先想Type1；OOP各邊黑線，先想Type2；病灶內drop再思考微觀脂。完全抵消條件、無drop便能「完全排除脂」的原稿措辭、pheochromocytoma及鐵的TE條件均已保留待核對，沒有把考題簡化擴張成通用規則。

### 參考來源（原定義保留）

[^7]: 官方 2017 詳解；Adrenal Masses: MR Imaging Features with Pathologic Correlation. RadioGraphics 2004;24:S73-S86：GRE T1化學位移in/out-of-phase成像有助鑑別腎上腺皮質腺瘤(微觀脂肪致反相位訊號下降);pheochromocytoma不含脂肪故反相位無訊號掉落，僅呈顯著對比強化;adrenal cysts屍檢盛行率罕見(約0.064-0.018%，非3-5%)。
[^1]: MRI 化學位移假影經實際查證（accessed 2026-06-17，Radiopaedia *chemical shift artifact*）：脂水頻率差；type1 頻率編碼方向位移(各序列)、type2 反相位抵消(需脂+水)；India ink 環繞器官；hemosiderosis out-of-phase 較亮(in-phase T2*)。
[^2]: Tier 1。Merkle EM 等，*Chemical Shift MR Imaging of the Adrenal Gland: Principles, Pitfalls, and Applications*，RadioGraphics 2016;36(2):414-432（DOI 10.1148/rg.2016150139；PubMed 26849154）＋脂水 3.5 ppm／1.5T 約 220 Hz、頻寬-像素位移換算（accessed 2026-06-29，mrimaster/mri-q chemical shift 教學頁）：化學位移成像原理、微觀脂肪反相位訊號掉落（腎上腺腺瘤、脂肪肝）、輕微掉落與早採反相位 TE 以減 T2* 等判讀陷阱。
[^3]: **Tier 1（全文已讀，via 個人訂閱 pubs.rsna.org，accessed 2026-07-01）** Hood MN 等／*In-Phase and Opposed-Phase Imaging: Applications of Chemical Shift and Magnetic Susceptibility in the Chest and Abdomen*，RadioGraphics 2019;39(4)。DOI 10.1148/rg.2019180043。重點：第一型沿頻率編碼方向呈黑白帶、隨高場強與低接收頻寬加重、脂水介面（腎/腎上腺/後腹腔）標示；第二型 opposed-phase 沿脂水介面對稱黑線勾邊；化學位移頻率差 **1.5T 約 225 Hz、3T 約 450 Hz**；**Teaching Point：無反相位訊號掉落不代表無脂肪（可能是純脂肪缺水，如 adrenal myelolipoma、Modic type 2、放療後脂肪骨髓），須合併脂肪抑制與非脂肪抑制影像判讀**；Dixon 法脂肪抑制可有 fat-water swap 陷阱，三點法可改善。
[^4]: Tier 2。Radiopaedia *black boundary artifact*（type 2 chemical shift / India ink artifact，accessed 2026-06-29）：反相位梯度迴訊、沿所有脂水介面 voxel 之黑線（不限頻率編碼方向）、與脂肪量無關、對稱環繞器官；與第一型區分。
[^5]: Tier 2。mriquestions.com *Chemical Shift 2nd Kind* 與 radiologykey.com *Chemical Shift Type 2 Artifact*（accessed 2026-06-29）：邊界 voxel 脂水相位相反相消產生黑線、各方向對稱、用以辨識器官邊界與確認反相位影像、回到 in-phase TE 即消失、與第一型及其他黑線偽影區分。
[^6]: *RadioGraphics*, Vol. 26, No. 5（2018 交換考題詳解 p.41 引用；Tier 1）。Dual gradient-echo IP/OOP 可顯示 T2* 效應偵測血鐵沉積症；磁化率偽影大小 ∝ TE，TE 越長偽影越大；縮小方法含改變編碼方向、縮短 TE、改用 FSE、增加梯度強度、避免窄頻寬、變薄層、平行成像。

## 題目
> [!question]- Which of the following description is true? (2017-329)
> **A（GRE T1化學位移in/out-of-phase成像有助鑑別腎上腺皮質腺瘤）**——腺瘤含微觀脂肪致反相位訊號下降。Pheochromocytoma不含脂肪、反相位無訊號掉落(B錯)；adrenal cysts屍檢盛行率罕見約0.064-0.018%（非3-5%，C錯）。[^7]

### 參考來源
[^1]: MRI 化學位移假影經實際查證（accessed 2026-06-17，Radiopaedia *chemical shift artifact*）：脂水頻率差；type1 頻率編碼方向位移(各序列)、type2 反相位抵消(需脂+水)；India ink 環繞器官；hemosiderosis out-of-phase 較亮(in-phase T2*)。
[^2]: Tier 1。Merkle EM 等，*Chemical Shift MR Imaging of the Adrenal Gland: Principles, Pitfalls, and Applications*，RadioGraphics 2016;36(2):414-432（DOI 10.1148/rg.2016150139；PubMed 26849154）＋脂水 3.5 ppm／1.5T 約 220 Hz、頻寬-像素位移換算（accessed 2026-06-29，mrimaster/mri-q chemical shift 教學頁）：化學位移成像原理、微觀脂肪反相位訊號掉落（腎上腺腺瘤、脂肪肝）、輕微掉落與早採反相位 TE 以減 T2* 等判讀陷阱。
[^3]: **Tier 1（全文已讀，via 個人訂閱 pubs.rsna.org，accessed 2026-07-01）** Hood MN 等／*In-Phase and Opposed-Phase Imaging: Applications of Chemical Shift and Magnetic Susceptibility in the Chest and Abdomen*，RadioGraphics 2019;39(4)。DOI 10.1148/rg.2019180043。重點：第一型沿頻率編碼方向呈黑白帶、隨高場強與低接收頻寬加重、脂水介面（腎/腎上腺/後腹腔）標示；第二型 opposed-phase 沿脂水介面對稱黑線勾邊；化學位移頻率差 **1.5T 約 225 Hz、3T 約 450 Hz**；**Teaching Point：無反相位訊號掉落不代表無脂肪（可能是純脂肪缺水，如 adrenal myelolipoma、Modic type 2、放療後脂肪骨髓），須合併脂肪抑制與非脂肪抑制影像判讀**；Dixon 法脂肪抑制可有 fat-water swap 陷阱，三點法可改善。
[^4]: Tier 2。Radiopaedia *black boundary artifact*（type 2 chemical shift / India ink artifact，accessed 2026-06-29）：反相位梯度迴訊、沿所有脂水介面 voxel 之黑線（不限頻率編碼方向）、與脂肪量無關、對稱環繞器官；與第一型區分。
[^5]: Tier 2。mriquestions.com *Chemical Shift 2nd Kind* 與 radiologykey.com *Chemical Shift Type 2 Artifact*（accessed 2026-06-29）：邊界 voxel 脂水相位相反相消產生黑線、各方向對稱、用以辨識器官邊界與確認反相位影像、回到 in-phase TE 即消失、與第一型及其他黑線偽影區分。
[^6]: *RadioGraphics*, Vol. 26, No. 5（2018 交換考題詳解 p.41 引用；Tier 1）。Dual gradient-echo IP/OOP 可顯示 T2* 效應偵測血鐵沉積症；磁化率偽影大小 ∝ TE，TE 越長偽影越大；縮小方法含改變編碼方向、縮短 TE、改用 FSE、增加梯度強度、避免窄頻寬、變薄層、平行成像。

## 考題
```dataview
list from #交換 where contains(concepts, "chemical-shift-artifact")
```
