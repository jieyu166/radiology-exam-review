---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: silhouette-sign
source_sha256: 235a70b235859b940d1534773247c30e347ee6bf7d3ce7a931ff81ade7f565ca
generation_method: builtin-imagegen
---

# Silhouette sign｜輪廓消失幫助定位

![[summary-graphics/images/batch20-20260925-silhouette-sign-v1.png]]

來源筆記：[[concepts/silhouette-sign]]

圖片管理：[[summary-graphics/assets/asset-ca45551bfb245edc]]

相關題目：[[questions/2020/2020-225|2020-225]]、[[questions/2022/2022-452|2022-452]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

已將擬真胸片改為平面示意；四個文字定位關係已讀回。灰階界面消失效果仍較示意化，請醫師優先確認是否須加強。

## 內容取捨

呈典型定位關係；圖像為示意，實際仍須排除投影與非肺實變原因。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: Chouhan M, et al. *Back to Basics – 'Must Know' Classical Signs in Thoracic Radiology.* J Clin Imaging Sci 2015（PMC4541161,開放全文已讀）。Silhouette sign：lesion 觸及心、主動脈或橫膈緣且該緣被遮蓋即陽性,鄰近密度差異形成影像對比;RML/lingula 各遮右/左心緣,下葉病灶遮橫膈與降主動脈,RUL 前段遮右氣管旁線,LUL 尖後段遮主動脈結;另含 cervicothoracic sign（前縱膈上緣鎖骨下變糊）與 hilum overlay sign（透過腫塊見肺門血管＝病灶在肺門前/後）。DOI: [10.4103/2156-7514.161977](https://doi.org/10.4103/2156-7514.161977)（According to PubMed）。
[^2]: Ely JW, et al. *Diagnosing left lower lobe pneumonia: usefulness of the 'spine sign' on lateral chest radiographs.* J Fam Pract 1996;43(3)（MDedge/JFP 存檔 PDF,開放全文已讀）：側位片椎體 lucency 正常向尾側遞增,下葉實變使下段椎體變白、打斷此遞增即 spine sign 陽性;陽性時有助診斷下葉肺炎,陰性可能誤導。
[^3]: 漏斗胸與右心旁脂肪墊偽 silhouette sign（The Radiology Assistant – Chest X-Ray Basic Interpretation;Wikipedia *Silhouette sign*,依摘要未讀全文）：右心緣旁模糊若無 air bronchogram 須考慮心外膜脂肪墊或前胸壁組織重疊,非肺炎。
[^4]: 漏斗胸偽 silhouette sign 徵象（Eurorad case 1678 *Pectus excavatum*,依摘要未讀全文）：右心緣模糊、右下肺內側密度增加、前肋陡斜、後肋水平、降主動脈緣消失,可酷似 RML 病變。
[^5]: *Silhouette sign (x-ray)*. Radiopaedia.org（rID 29979，DOI 10.53347/rID-29979，實際查證 accessed 2026-07-06）：silhouette sign 又稱 loss of silhouette/loss of outline sign——相鄰或病灶與正常結構「同衰減」時解剖邊界消失，用以在正面胸片定位病灶。定位對應：**left heart border→lingular segments of the left upper lobe**；right heart border→RML 或右下葉內側；right/left hemidiaphragm→同側 lower lobe；aortic knuckle→LUL；right paratracheal stripe→RUL；descending aorta→LLL。

## 精確生成提示詞

```text
Use case: scientific-educational. Create ONE polished landscape 16:9 medical Summary infographic for a Traditional Chinese radiology Obsidian vault. White background, navy/teal headings, restrained coral pathological highlights, large crisp Traditional Chinese typography with English medical labels. Attractive anatomically meaningful illustrations occupy at least half; concise text panels. It is a teaching SCHEMATIC, NOT a real scan or diagnosis. No invented facts, statistics, references or extra text. All labels exactly as supplied; no numbered citations. Include small but clearly readable footer verbatim: 「教學示意｜待醫師覆核」. Title verbatim: Silhouette sign｜輪廓消失幫助定位. Composition: Four frontalchestxray-style schematic panels (notreal): highlightrightheartborder/RML, leftheartborder/lingula, rightdiaphragm/RLL, leftdiaphragm/LLL. Mark R onviewerleftinallpanels. Insets accurate opacitycontactsdesignatedborderonly.. Text verbatim (one phrase per panel; bars separate labels): 右心緣消失 → 右中葉|左心緣消失 → 舌葉|右橫膈輪廓消失 → 右下葉|左橫膈輪廓消失 → 左下葉|原理：相鄰且密度相近，界面消失. Only clearly drawn medical illustrations; no photorealistic synthetic scans. No extra labels.
```

## 修正提示詞

```text
Keep four columns, exactalltext, R markers and footer. Replace ALL four upper realistic CXR panels with simple flat gray-and-white chest silhouettes (no ribtexture, no xrayphotoappearance). Demonstrate loss of interface correctly: panel1 white opacity in viewerleft medialmidlung merges seamlessly with SAMEwhite heart so RIGHT cardiac border truly disappears in that segment; panel2 corresponding LEFTheartborder onviewerright mergeswithlingulaopacity; panel3 white rightlowerlungopacity continuouswithwhiterighthemidiaphragm so rightdiaphragmaticline disappears; panel4 leftlowerlungopacity continuouswithwhitelefthemidiaphragm. NO outline at the erased interface. Show preservedotherborders with finegraylines. Keep lowercoloranatomyminiatures, alltext. These are simple teaching graphics, no syntheticradiographs.
```
