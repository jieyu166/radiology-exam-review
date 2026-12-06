---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - Physics
source_concept: photoelectric-effect-conditions
source_sha256: b24c48e3283122da14638a9e28448d353809a8decdcf3a60ad15f82f4bce150a
date: 2026-09-09
---

# 光電效應：結合能與吸收邊緣

![[summary-graphics/images/remaining-other-photoelectric-effect-conditions-v1.png]]

來源概念：[[concepts/photoelectric-effect-conditions]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 光子被完全吸收，放出光電子。[^1]
- 須達到該電子殼層的結合能。[^1]
- 跨過吸收邊緣時，吸收會突增。[^1]
- 高原子序材料通常有較強光電吸收。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1564webNew-74666420.pdf)

## 醫師覆核提醒

不把Z³/E³當所有能量與殼層通用精確公式；低於K-edge仍可能其他殼層光電效應。

## 相關題目

- [[questions/2020/2020-380]]

## 本次生成／校正提示詞

```text
Scientific-educational infographic, Traditional Chinese, landscape 16:9 white navy teal, consistent with existing medical summary graphics. Title「光電效應：結合能與吸收邊緣」. Four exact concise points: 「光子被完全吸收，放出光電子。」 「須達到該電子殼層的結合能。」 「跨過吸收邊緣時，吸收會突增。」 「高原子序材料通常有較強光電吸收。」. Visual: simple atom photon enters inner electron leaves, no outgoing photon. Three cards explain binding threshold/absorptionedge/highZ; no quantitative graph and no claim zero totalabsorption below Kedge. Footer「教學概念圖｜待醫師覆核」. Do not invent further claims. Clearly diagrammatic not real medical scan.
Correction: Precise object edit of main upper-right atom diagram only: retain exactly three concentric circular shells, move the dashed vacancy circle and incoming photon tip and outgoing electron arrow base together onto the INNERMOST shell at its top (12 oclock), closest to nucleus. Connect label 內層電子（如 K 殼層） to this vacancy. No vacancy on middle shell. Preserve all texts/cards, atom nucleus and footer. Remove unrequested top-right and bottom-left slogans only. Clear scientific schematic.
```

## Imagegen prompt

```text
Scientific-educational infographic, Traditional Chinese, landscape 16:9 white navy teal, consistent with existing medical summary graphics. Title「光電效應：結合能與吸收邊緣」. Four exact concise points: 「光子被完全吸收，放出光電子。」 「須達到該電子殼層的結合能。」 「跨過吸收邊緣時，吸收會突增。」 「高原子序材料通常有較強光電吸收。」. Visual: simple atom photon enters inner electron leaves, no outgoing photon. Three cards explain binding threshold/absorptionedge/highZ; no quantitative graph and no claim zero totalabsorption below Kedge. Footer「教學概念圖｜待醫師覆核」. Do not invent further claims. Clearly diagrammatic not real medical scan.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
