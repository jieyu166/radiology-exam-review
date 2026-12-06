---
publish: false
status: image-generated-needs-physician-review
source_concept: ultrasound-artifacts
source_concepts:
  - ultrasound-artifacts
source_sha256: dff7120692e731e014f47bfdfbcb7ebaabf0fce2a28bfd73d62d479d228daf4f
date: 2026-09-09
---

# ultrasound-artifacts｜概念圖覆核

![[summary-graphics/images/remaining-other-ultrasound-artifacts-v2.png]]

來源：[[concepts/ultrasound-artifacts]]

> [!warning] 待醫師覆核
> AI 教學示意非真實病例；原筆記未修改，未發布。

## 本圖範圍

限定後方增強/聲影/殘響/鏡像四種常見B-mode外觀；不是全篇偽影清單。

## 查核來源

[Artifacts in Musculoskeletal Ultrasonography: From Physics to Clinics](https://pmc.ncbi.nlm.nih.gov/articles/PMC7555047/)（2026-09-09 公開摘要／段落查核）
保留原稿 ring-down及SCI考題爭議，不納入此圖；本圖僅做外觀與基本成因。

## 圖面 QA

已修正殘響等間距、鏡像等距關係，移除錯誤同深度補充句，白底與覆核頁腳清楚。四欄均註示意；不是完整偽影清單。

## imagegen prompt

```text
Landscape scientific educational infographic Traditional Chinese pure white navy teal. Title "超音波偽影｜四種常見外觀". Four equal flat schematics no real scans. Panel1 circle fluid cyst with brighter column below "後方增強｜相對低衰減，後方較亮". Panel2 bright small stone with dark column below "聲影｜高衰減／強反射，後方較暗". Panel3 a single strong horizontal reflector at shallow depth and several equally spaced thinner lines deeper "殘響｜多次反射，重複平行亮線". Panel4 bright horizontal reflector, single object above, dashed duplicate at equal depth below "鏡像｜強反射面對側的假性副本". All diagrams label "示意". Bottom "改變切面與角度，結合解剖核對；本圖非完整偽影清單". Footer "教學概念圖｜待醫師覆核". No wave direction errors, no scanner values, no ringdown or aliasing.

Edit:
Fix this infographic. Make background pure white and title/footer solid navy readable, no dark gradient. Remove ALL four added paragraphs beneath the schematic panels (keep short one-line descriptions under each heading). In reverberation panel, make bright horizontal lines evenly spaced including spacing from the top strongest reflector to first repeated line; each deeper line slightly fainter. In mirror panel make upper real oval and lower dashed oval exactly equal distances above/below strong reflector. Keep four labels 示意 and bottom reminder. Do not add text.

Edit:
Add the required readable dark navy footer "教學概念圖｜待醫師覆核" in the white margin at bottom center. Keep everything else exactly unchanged.
```

## 相關題目

- [[questions/2016/2016-192]]
- [[questions/2016/2016-193]]
- [[questions/2018/2018-105]]
- [[questions/2018/2018-240]]
- [[questions/2021/2021-068]]
- [[questions/2021/2021-069]]

## 主審讀回校正 v2

第三欄殘響原線距不一致，改成四條等距亮線，頁腳保留；主 agent 重新讀回。

```text
Precise scientific correction only third column 殘響 of this infographic. Replace all existing parallel white echo lines inside that third US sector with EXACTLY FOUR straight horizontal bright lines at depths 30%,45%,60%,75% measured down the sector. They must have identical vertical spacing from one line to the next; each spans sector width and decreases brightness gently with depth. Do not draw any extra fifth line. Preserve third title and explanation, all other three panels, footer and bottom warning unchanged. Reverberation spacing must be equal.
```
