---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: wrist-ulnar-variance-carpal-instability
source_sha256: 4c08177582dc1e2e528e506c4cbb05b200577e37801062915f6fff4ff1c62261
generation_method: builtin-imagegen
---

# 腕部判讀｜尺骨長度與月狀骨方向

![[summary-graphics/images/batch20b-20260925-wrist-ulnar-variance-carpal-instability-v1.png]]

來源筆記：[[concepts/wrist-ulnar-variance-carpal-instability]]

圖片管理：[[summary-graphics/assets/asset-092f418386f0e2ec]]

相關題目：[[questions/2022/2022-292|2022-292]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

右兩格已改為掌背方向示意，保留 DISI／SL、VISI／LT 文字配對；月狀骨傾斜輪廓與尺骨測量參考線請覆核。

## 內容取捨

聚焦尺骨撞擊與腕骨不穩定，省略將負尺骨變異等同 Kienböck。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: **Radiopaedia** — Ulnar impaction syndrome（rID 9805，DOI [10.53347/rID-9805](https://doi.org/10.53347/rID-9805)，accessed 2026-07-05）：ulnar impaction 多伴 positive ulnar variance 或橈骨背傾；撞擊 lunate 尺側／triquetrum 橈側，對應 Palmer class II TFCC 連續光譜；平片可見 subchondral 硬化與囊變，分佈於 ulnar/lunate/triquetral。另 Radiopaedia — Volar intercalated segment instability（VISI，accessed 2026-07-05）：主要涉及 ulnar arcuate 韌帶尺側半與 **lunotriquetral** 韌帶。
[^2]: **Tier 1（STATdx / Elsevier）** — *Carpal Impaction Syndromes*, STATdx（Elsevier, accessed 2026-07-05）：ulnar impaction 位置為 lunate 尺側＋triquetrum 橈側 ± positive ulnar variance；MR 表現 T1 低訊號、T2 高訊號骨髓水腫伴囊變與硬化；診斷要點強調「若明顯 positive ulnar variance 需評估進階退化」、MR 為早期病變（含 TFC 與 LTL 撕裂）之關鍵；TFC 尺側附著的條紋狀正常訊號為判讀陷阱。原題引用之教科書（Resnick, *Bone and Joint Imaging*, 3e）為同向權威來源。
[^3]: **Radiopaedia** — Kienböck disease（lunatomalacia，accessed 2026-07-05）：lunate 之骨壞死，與 **negative ulnar variance** 顯著相關；scaphoid 骨壞死為 Preiser disease（獨立條目），故 scaphoid 骨壞死非 Kienböck。
[^4]: **Radiopaedia** — Volar intercalated segment instability 與 Carpal instability（accessed 2026-07-05）：VISI＝lunate 掌傾（LT 韌帶為主）、DISI＝lunate 背傾（SL 韌帶為主，較常見）。故 lunotriquetral dissociation 可導致 VISI。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「腕部判讀｜尺骨長度與月狀骨方向」. Four diagram cards: positive vs negative ulnar variance simplified distal radius ulna; ulnar impaction medial lunate contact; DISI lunate dorsal tilt associated scapholunate; VISI volar tilt associated lunotriquetral. Exact text「正尺骨變異：尺骨相對較長」「尺骨撞擊：注意 TFCC 與尺側月狀骨」「DISI：月狀骨背傾／SL 損傷」「VISI：月狀骨掌傾／LT 損傷」. Every side view mark掌側/背側. Bottom「尺骨變異受姿勢影響；需整合影像判讀」.
```

## 修正提示詞

```text

Keep left two panels and all headings. Replace right two detailed anatomical illustrations with SIMPLE schematic lateral diagrams: distal radius at BOTTOM, a crescent lunate above radius, a round capitate above lunate. Palm LEFT dorsal RIGHT. DISI lunate distal concavity tilts RIGHT/dorsally. VISI distal concavity tilts LEFT/palmarly. orange direction arrows. No extra ligaments drawn or leader lines locating ligaments; retain SL and LT association only in existing headings. Label new diagrams「側位方向示意」. Do not add extra bones above capitate. Keep footer.
```
