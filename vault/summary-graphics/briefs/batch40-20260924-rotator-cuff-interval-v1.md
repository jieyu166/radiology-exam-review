---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: rotator-cuff-interval
source_sha256: 2d0b821f53abda3513dc3bd2469d2a052af5a28057a6fdc3fd0a8b4642fc6e8b
generation_method: builtin-imagegen
---

# Rotator interval：長頭腱與穩定結構

![[summary-graphics/images/batch40-20260924-rotator-cuff-interval-v1.png]]

來源與考題：[[concepts/rotator-cuff-interval]]
圖片管理：[[summary-graphics/assets/asset-0aa297ab5cf7ca83]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已移除不準確的骨性附著定位，改為 CHL、SGHL 與 LHBT 的關係示意。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: Petchprapa CN, et al. *The Rotator Interval: A Review of Anatomy, Function, and Normal and Abnormal MRI Appearance.* AJR Am J Roentgenol. 2010 — 旋轉肌間隙邊界、CHL/SGHL/LHBT、sagittal 評估 CHL、adhesive capsulitis 之 CHL／關節囊增厚與脂肪三角消失。https://ajronline.org/doi/10.2214/AJR.10.4406（摘要層級／全文需訂閱）
[^2]: Radiopaedia — *Rotator cuff interval* / *Coracohumeral ligament*。間隙三角邊界、CHL 起止與內外側束、SGHL 與 CHL 合力防止 LHBT 半脫位。https://radiopaedia.org/articles/rotator-cuff-interval（免費）
[^3]: **Tier 1（全文已讀，via 個人訂閱 pubs.rsna.org，accessed 2026-07-01）** Nakata W, Katou S, Fujita A, Nakata M, Lefor AT, Sugimoto H. *Biceps Pulley: Normal Anatomy and Associated Lesions at MR Arthrography.* RadioGraphics 2011;31(3):791–810. https://doi.org/10.1148/rg.313105507。滑車由 SGHL＋CHL＋subscapularis 遠端附著構成；**屍體對照研究（32 肩）：一般 MRI 僅顯示 LHBT 關節外段＋部分關節內段，MR 關節攝影於全部病例完整顯示整條 LHBT**；**oblique coronal 不適合評估 interval，oblique sagittal（平行 glenoid fossa、垂直旋轉肌長軸）為最佳切面**，axial 評估 LHBT 位置，建議 <3 mm 高解析＋高矩陣；LHBT 內側／前方脫位機制；pulley lesion 可由退化、急性外傷、反覆微創傷或合併旋轉肌撕裂引起；內轉位顯示吊索。補充免費綜述 PMC5568533（*The Rotator Interval – A Link Between Anatomy and Ultrasound* — interval 三角邊界、CHL LCHL/MCHL 分束、內外側 pulley complex 防 antero-medial 脫位）。https://pmc.ncbi.nlm.nih.gov/articles/PMC5568533/（免費全文）
[^4]: Habermeyer 分類（biceps pulley injury）— Group 1：孤立 SGHL；2：＋supraspinatus 關節側部分撕裂、LHBT 前移；3：＋subscapularis 關節側部分撕裂、LHBT 脫入 subscapularis；4：supraspinatus＋subscapularis 皆受累、LHBT 完全脫出滑車。https://radiopaedia.org/articles/habermeyer-classification-of-biceps-pulley-injury（免費）;原始研究 PMC7256895（*Lesions of the biceps pulley: a prospective study and classification update* — 100 例中 Group 1/2/3/4 分別 3/20/6/35；LCHL 損傷 95%、MCHL-SGHL 損傷 64%）。https://pmc.ncbi.nlm.nih.gov/articles/PMC7256895/（免費全文）
[^5]: *An MRI Study of Symptomatic Adhesive Capsulitis* / ESR ECR 教學海報 — adhesive capsulitis 之 CHL 與 interval 關節囊增厚定量、interval 強化／水腫。https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3474834/（免費全文）
[^6]: *Adhesive Capsulitis of the Shoulder: Current Concepts on the Diagnostic Work-Up and Evidence-Based Protocol for Radiological Evaluation.* PMC10670865 — CHL ≥4 mm（sp 95%、sn 59%）、interval 關節囊 ≥7 mm（sp 86%、sn 64%）、subcoracoid fat triangle 消失（sp 100%、sn 32%,早期 stage 1–2 較常見）、fluid-sensitive 高訊號＋注射後強化。https://pmc.ncbi.nlm.nih.gov/articles/PMC10670865/（免費全文）

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「Rotator interval：長頭腱與穩定結構」. Content and visual specification: Center simple blue tendon rope LHBT supported by two schematic sling ribbons CHL and SGHL. Clearly label「肱二頭肌長頭腱 LHBT」「喙肱韌帶 CHL」「上盂肱韌帶 SGHL」. Bottom「滑車結構協助穩定 LHBT；損傷時評估腱不穩。」Caption「關係示意，非完整解剖。」 Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
Edit this infographic to correct the identified error. Keep Traditional Chinese, 16:9 opaque white background, navy/teal style. Remove ALL shoulder, bone, muscle anatomy illustrations. Replace with one abstract rope labelled LHBT supported by two bands labelled CHL and SGHL, without bony attachments. Caption 韌帶與肌腱關係示意. Preserve title and existing core text. Footer exactly 教學示意圖｜待醫師覆核. Do not add extra claims.
```
