---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: spinal-metastasis-pathways
source_sha256: a3e7300a637052721de6093d0de635f261968470f7d5f39893995e98a39a62e6
generation_method: builtin-imagegen
---

# 脊柱轉移：三種擴散路徑

![[summary-graphics/images/batch40-20260924-spinal-metastasis-pathways-v1.png]]

來源與考題：[[concepts/spinal-metastasis-pathways]]
圖片管理：[[summary-graphics/assets/asset-6a3b83bd5633b62a]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已移除不精確脊髓／椎間盤定位圖，改為血行、CSF、直接侵犯三條抽象路徑。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 官方 2017 詳解（題目所引，Diagnostic Imaging: Spine, 2004, IV:1-p3）——脊椎/脊髓轉移途徑含血行（最常見，Batson 靜脈叢）、CSF 擴散、直接侵犯、淋巴（因缺典型淋巴引流最少見）。與 [^3] STATdx 一致。
[^2]: *Spinal metastasis*. Radiopaedia.org, rID-13677, DOI 10.53347/rID-13677（輔助來源）——擴散途徑：haematogenic（arterial/venous、Batson venous plexus）、direct invasion、lymphatic（沿 root sleeves）、CSF；可硬膜外延伸。
[^3]: **Tier 1** Ross JS. *Spread of Neoplasms*（Spine, Overview）. STATdx, Elsevier, updated 02/12/25（19 refs；實際查證 accessed 2026-07-03）——四途徑：直接侵犯（肺→胸壁→椎旁、攝護腺/膀胱/腸→presacral、鼻咽→clivus/顱神經；**多由椎體經後縱韌帶進硬膜外，前縱韌帶/椎間盤較耐侵犯→腫瘤 spares disc、以椎體為中心，與感染以椎間盤為中心區分**）；淋巴（相對次要、脊柱缺典型淋巴）；**血行為主力，Batson plexus 無瓣膜、與 vena cava/spinal/portal/azygos/intercostal/pulmonary/renal 相通、血流隨胸腹壓變化；攝護腺經 Batson、乳癌經 azygos→Batson；僅 5–10% 門脈分流至 Batson 解釋 GI/GU 低頻**；CSF（原發 CNS medulloblastoma/ependymoma/pineal/astrocytoma/lymphoma/choroid plexus/retinoblastoma，或繼發肺乳癌軟腦膜）；40% 癌症發生轉移、脊柱最常見骨轉移、胸 70%>腰 20%>頸 10%、M:F 3:2、攝護腺/肺/乳；臨床持續背痛、硬膜外延伸致背痛無力、感覺平面低於壓迫 1–2 節段。原「官方/Radiopaedia」弱來源已由本次 STATdx Tier 1 查核升級。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「脊柱轉移：三種擴散路徑」. Content and visual specification: Three conceptualcards「血行：動脈／椎靜脈叢」vessels→vertebraicon;「CSF：軟腦膜／drop metastasis」fluid→thecalsacicon;「直接侵犯：鄰近病灶延伸」adjacentmassarrow. Bottom「先分骨、硬膜外與軟腦膜位置，再思考路徑。」No percentages or absenceoflymphatics. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
Edit this infographic to correct the identified error. Keep Traditional Chinese, 16:9 opaque white background, navy/teal style. Replace ALL detailed spine illustrations with abstract route diagrams: 血行：動脈／椎靜脈叢 → 椎骨 ; CSF：沿腦脊髓液空間播散 ; 直接侵犯：鄰近病灶連續延伸. No anatomical cord/CSF cross-section, no disc invasion drawing. Keep title, bottom principle and footer. Footer exactly 教學示意圖｜待醫師覆核. Do not add extra claims.
```
