---
publish: false
subspecialty:
  - CV
  - CH
source_concept: vascular-rings-slings
source_concepts:
  - vascular-rings-slings
  - innominate-artery-compression
source_sha256: fbf5d221f23da7b03f3c569a51701322bbcc841c5f8f419344bbb05a9d0a6187
status: image-generated-needs-physician-review
---

# 血管性氣道壓迫：三種關係

![[summary-graphics/images/remaining-chcv-vascular-rings-slings-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/vascular-rings-slings]]、[[concepts/innominate-artery-compression]]

## 範圍與圖中文字

- 完整血管環包繞氣管食道；肺動脈 sling 的 LPA 自 RPA 起源走氣管與食道之間。[^1]
- 無名動脈在氣管前方壓迫，須配合症狀評估。[^1]
- CTA/MRA 描繪血管氣道關係，動態評估氣道軟化。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC4141344/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC10326748/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2018/2018-392]]

## 圖像讀回 QA

已逐張視覺讀回，核心關係、病灶型態與限制清楚，待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文白底深藍青綠醫師教學圖，標題「血管性氣道壓迫：三種關係」。三欄纯平面簡化軸向關係，不畫整套血管起源。每欄由上至下標「前」再氣管圓，再食道小圓，再「後」。左「完整血管環」紅色封閉環同時環繞氣管及食道，文字「例：雙主動脈弓」。中「肺動脈 sling」紅色橫線只從氣管與食道之間通過，文字「LPA 自 RPA 起源」「穿行氣管與食道之間」。右「無名動脈壓迫」紅色橫線在氣管前方，氣管前緣輕微凹陷，字「在氣管前方壓迫」「須配合症狀評估」。所有圖旁注明「關係示意，非完整血管解剖」。底部「CTA／MRA 描繪血管與氣道」「動態評估合併氣道軟化」。不給狹窄手術閾值。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
