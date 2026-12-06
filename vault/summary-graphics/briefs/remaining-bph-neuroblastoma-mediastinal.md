---
publish: false
source_concept: neuroblastoma-mediastinal
source_sha256: a629359204d4c13685d2e33b95b5c5be0b395867ed245387c547a4c0641e6ff1
status: image-generated-needs-physician-review
---

# 兒童後縱膈 Neuroblastoma

![[summary-graphics/images/remaining-bph-neuroblastoma-mediastinal-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/neuroblastoma-mediastinal]]

相關題目：[[2018-102]]

## 圖中文字與來源

- 胸腔神經母細胞瘤可由後縱膈交感神經鏈起源。[^1]
- CT可評估腫塊及鈣化，MRI評估椎管內延伸與脊髓壓迫。[^1]
- 年齡、位置與椎孔關係一起判讀。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [兒童後縱膈 Neuroblastoma 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC4419422/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

首版椎孔箭頭誤指脊髓，二次imagegen修改後已完全移除錯箭頭；選定版保留脊髓正確箭頭，紫色腫塊椎旁延伸。軸位解剖為簡化示意，待醫師覆核。

## 完整 imagegen prompt

```text
Create white opaque 16:9 Traditional Chinese radiology concept infographic navy teal, title '兒童後縱膈 Neuroblastoma'. Main left schematic axial thorax clearly anterior at top 後 at bottom, two pale lungs lateral, vertebral body at posterior midline, spinal canal immediately posterior to vertebral body. Lobulated purple paravertebral mass is adjacent to vertebral body on one side, contains tiny white calcification dots, extends through lateral neural foramen into extradural spinal canal as narrow dumbbell bridge, displacing but NOT invading cord. Label '椎旁腫塊', '鈣化', '椎孔內延伸'. Right three cards exactly '交感神經鏈來源', 'CT：腫塊與鈣化', 'MRI：椎管內延伸、脊髓壓迫'. Bottom '兒童後縱膈腫塊：年齡、位置與椎孔關係一起看'. Footer '概念示意｜待醫師覆核'. No actual CT, no statistics, no treatment, preserve correct vertebral canal relation.

EDIT1:
Edit previous neuroblastoma infographic. Keep same layout and main diagram, but move the arrowhead from label '椎孔內延伸' so it points to the PURPLE narrow tumor bridge at the left lateral edge of the spinal canal, not the yellow spinal cord. Keep separate 脊髓 arrow on yellow cord. Remove all smaller explanatory sentences below each of the three right-side card headings: keep ONLY headings 交感神經鏈來源, CT：腫塊與鈣化, MRI：椎管內延伸、脊髓壓迫. Do not add new text. Everything else unchanged.

EDIT2:
Remove the entire annotation box reading 椎孔內延伸 and its arrow/leader line from the center spinal area. Remove both completely and fill with surrounding background anatomy. Keep the separate 脊髓 annotation unchanged. No other modifications. No replacement arrow.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
