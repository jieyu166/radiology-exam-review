---
publish: false
status: image-generated-needs-physician-review
subspecialty:
  - US
  - Physics
source_concept: doppler-optimization
source_sha256: 65e064020b0c017a95629b2a84a10164d0b6615dd62029e9d6222fdfa2c4bee5
date: 2026-09-09
---

# Doppler 最佳化：慢流與雜訊的取捨

![[summary-graphics/images/remaining-other-doppler-optimization-v1.png]]

來源概念：[[concepts/doppler-optimization]]

> [!warning] 待醫師覆核
> AI 生成教學示意，非真實病例；本輪圖稿供本機審核。

## 圖中文字

- 降低 PRF／scale 有助慢流顯示。[^1]
- PRF 過低可能產生 aliasing。[^1]
- 增益過高會增加雜訊假象。[^1]
- wall filter 過高會濾掉慢流。[^1]

## 查核來源

[^1]: 本輪公開網頁摘要／段落查核（2026-09-09），未宣稱付費全文已閱讀。[來源 1](https://pubmed.ncbi.nlm.nih.gov/15143220/)

## 醫師覆核提醒

不使用0度速度最真或固定20–30%誤差；非一律增加發射功率。圖為操作概念，非固定protocol。

## 相關題目

- [[questions/2016/2016-091]]

## 本次生成／校正提示詞

```text
Scientific-educational infographic, Traditional Chinese, landscape 16:9 white navy teal, consistent with existing medical summary graphics. Title「Doppler 最佳化：慢流與雜訊的取捨」. Four exact concise points: 「降低 PRF／scale 有助慢流顯示。」 「PRF 過低可能產生 aliasing。」 「增益過高會增加雜訊假象。」 「wall filter 過高會濾掉慢流。」. Visual: four parameter cards with simple knobs, each exact point. Center slowflow vessel with labelled schematic blue dots, two arrows toward optimalsettings. No spectral traces no numerical settings. Footer「教學概念圖｜待醫師覆核」. Do not invent further claims. Clearly diagrammatic not real medical scan.
Correction: Remove ONLY the unsolicited marketing elements: bottom left "Ultrasound for a Better Tomorrow", bottom right leaf icon and slogan, and subtitle beneath main title. Replace central vessel subtitle 慢流（低速度、低訊號） with 慢流示意. Preserve medical cards, title and footer 教學概念圖｜待醫師覆核. No other changes.
```

## Imagegen prompt

```text
Scientific-educational infographic, Traditional Chinese, landscape 16:9 white navy teal, consistent with existing medical summary graphics. Title「Doppler 最佳化：慢流與雜訊的取捨」. Four exact concise points: 「降低 PRF／scale 有助慢流顯示。」 「PRF 過低可能產生 aliasing。」 「增益過高會增加雜訊假象。」 「wall filter 過高會濾掉慢流。」. Visual: four parameter cards with simple knobs, each exact point. Center slowflow vessel with labelled schematic blue dots, two arrows toward optimalsettings. No spectral traces no numerical settings. Footer「教學概念圖｜待醫師覆核」. Do not invent further claims. Clearly diagrammatic not real medical scan.
```

## 圖像讀回 QA

已視覺讀回標題、圖文對應、警語及待覆核頁腳；圖像為示意，不視為醫師核准。
