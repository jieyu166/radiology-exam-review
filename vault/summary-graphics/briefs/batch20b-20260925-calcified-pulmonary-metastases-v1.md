---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: calcified-pulmonary-metastases
source_sha256: 3fd40cd057b4cf21ac2263ffc8c06d2c121273cd514a2ff12c7950011d2421c1
generation_method: builtin-imagegen
---

# 鈣化肺轉移｜有鈣化不一定良性

![[summary-graphics/images/batch20b-20260925-calcified-pulmonary-metastases-v1.png]]

來源筆記：[[concepts/calcified-pulmonary-metastases]]

圖片管理：[[summary-graphics/assets/asset-6a3e365cc831d984]]

相關題目：[[questions/2016/2016-141|2016-141]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已移除模型自行延伸的段落，保留四類來源與兩種 calcium 名稱區別；非病理切片。

## 內容取捨

只整理來源列出的病因；不放鈣化 HU 或專一性數值。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: Khan AN, et al. *The calcified lung nodule: What does it mean?* **Annals of Thoracic Medicine** 2010;5(2):67-79（PMC2883201，開放全文，accessed 2026-06-29）。鈣化轉移原發含 osteogenic/chondrosarcoma/synovial sarcoma/giant cell tumor/malignant mesenchymoma、papillary 與 mucinous adenocarcinoma、偶見 medullary thyroid；治療後亦可鈣化；良性 4 型態（central/laminated/diffuse/popcorn）；其他型態不可視為良性；bronchogenic ca ~10% 可鈣化；≥200 HU 視為鈣化；瀰漫性小鈣化結節 DDx 含 alveolar microlithiasis。
[^2]: Tomography 2025. *Calcified Lung Nodules: A Diagnostic Challenge in Clinical Daily Practice*（PMC11946818，開放全文，accessed 2026-06-29）。鈣化轉移三大機轉：bone formation/ossification（osteosarcoma、chondrosarcoma）、壞死後 dystrophic calcification（synovial sarcoma、papillary thyroid、GCT）、mucinous adenocarcinoma 之 mucoid calcification；治療後退化亦可鈣化；惡性常為 amorphous/punctate，吞噬既有鈣化結節可成偏心鈣化。
[^3]: **Tier 1（全文已讀，via 個人訂閱 pubs.rsna.org，accessed 2026-07-03）** Digumarthy SR, et al. *Atypical Pulmonary Metastases: Patterns and Clinical Significance.* **RadioGraphics** 2025. doi:10.1148/rg.240202。鈣化／骨化轉移四機轉：**營養不良性鈣化**（papillary/medullary thyroid、GCT、synovial sarcoma、治療後如 choriocarcinoma；退化細胞可生 psammoma body，**假說為限制惡性擴散之主動生物機轉**）、**黏液鈣化**（mucin 產生腫瘤：黏液性肺/腸胃道/乳癌）、**成骨（osteosarcoma）與成軟骨（chondrosarcoma）**；治療後可於消退病灶處新生鈣化。**非典型生長速率**：肉瘤轉移中位倍增時間可低至 25–35 天（快速生長不一定是感染/發炎）；濾泡性甲狀腺癌 VDT 約 1.3 年、adenoid cystic carcinoma 中位 342 天（惰性）。**「良性」轉移**（組織學良性但會轉移、緩慢生長）：benign metastasizing leiomyoma（子宮）、meningioma、骨 GCT、HPV papillomatosis、唾液腺 pleomorphic adenoma——影像無法單獨鑑別，緩慢生長為典型特徵。
[^4]: **Tier 1（全文已讀，via 個人訂閱 pubs.rsna.org，accessed 2026-07-01）** *Pulmonary Calcification and Ossification: Pathogenesis, CT Appearance, and Specific Disorders.* **RadioGraphics** 2025. doi:10.1148/rg.240110。重點：**MPC 血清鈣／磷持續升高、DPC 血清鈣磷正常**為兩者鑑別關鍵；hamartoma popcorn 鈣化見於 20–30%、脂肪成分見於 60%（pathognomonic）；carcinoid 粗大鈣化 8–26%（大型中央腫瘤更常見）、大細胞神經內分泌癌偏心／點狀鈣化可達 10%；鈣化肺轉移原發腫瘤含 osteosarcoma、chondrosarcoma、synovial sarcoma、mucinous adenocarcinoma、papillary thyroid carcinoma、**治療後絨毛膜癌（treated choriocarcinoma）**；psammomatous calcification（psammoma bodies）為營養不良性鈣化之亞型，圓形同心層狀鈣化小體。
[^5]: Belém LC, et al. *Metastatic pulmonary calcification: high-resolution computed tomography findings in 23 cases.* **Radiologia Brasileira** 2017;50(4):231-236（PMC5586513，開放全文，accessed 2026-06-29）。MPC = 高鈣血症下鈣鹽沉積於正常肺實質（肺泡基底膜），非腫瘤結節；常見慢性腎病＋次發性副甲狀腺亢進；HRCT：中央小葉毛玻璃結節（常含鈣化）、高密度實變、小鈣化結節，多雙側。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「鈣化肺轉移｜有鈣化不一定良性」. Lung with nodules central, four surrounding illustrated cards:「骨／軟骨肉瘤：腫瘤基質鈣化」「黏液性腺癌」「甲狀腺癌」「治療後轉移灶」. Bottom two separate boxes:「Calcified metastases：腫瘤轉移」「Metastatic pulmonary calcification：代謝性鈣沉積，非腫瘤轉移」.
```

## 修正提示詞

```text
Keep illustrations and title. Replace ALL prose paragraphs in the four cards with ONLY their headings: 骨／軟骨肉瘤：腫瘤基質鈣化; 黏液性腺癌; 甲狀腺癌; 治療後轉移灶. Remove the subtitle paragraph. Bottom boxes retain ONLY headings Calcified metastases：腫瘤轉移 and Metastatic pulmonary calcification：代謝性鈣沉積，非腫瘤轉移. No additional paragraphs. Preserve pending review footer.
```
