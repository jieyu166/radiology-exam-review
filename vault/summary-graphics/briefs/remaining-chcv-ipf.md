---
publish: false
subspecialty:
  - CH
source_concept: ipf
source_concepts:
  - ipf
  - nonspecific-interstitial-pneumonia
source_sha256: 235f391ea4de92d5a67611fdb3a9a84cd128639c0ce9c0044b6d43068cf8270c
status: image-generated-needs-physician-review
---

# UIP 與 NSIP：辨認纖維化型態

![[summary-graphics/images/remaining-chcv-ipf-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/ipf]]、[[concepts/nonspecific-interstitial-pneumonia]]

## 範圍與圖中文字

- UIP 型態偏肺底與胸膜下，蜂窩肺、牽引性支氣管擴張與網狀影；probable UIP 無蜂窩肺。[^1]
- NSIP 常見磨玻璃、細網狀影與牽引性支氣管擴張，可有相對胸膜下保留。[^1]
- UIP 是影像型態，IPF 診斷仍需排除已知原因並整合臨床。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9851481/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC6957301/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2017/2017-158]]
- [[questions/2018/2018-038]]
- [[questions/2018/2018-179]]
- [[questions/2018/2018-264]]
- [[questions/2020/2020-238]]
- [[questions/2021/2021-148]]
- [[questions/2021/2021-229]]
- [[questions/2021/2021-230]]
- [[questions/2021/2021-328]]
- [[questions/2022/2022-253]]
- [[questions/2022/2022-261]]
- [[questions/2022/2022-377]]

## 圖像讀回 QA

已視覺讀回：分布與文字清楚，UIP 與 IPF 未混同；NSIP 保留非必然用語。待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
製作繁體中文醫師放射教學概念圖，白底深藍青綠大字，橫向兩欄對照，標題「UIP 與 NSIP：辨認纖維化型態」。左欄「UIP 型態」下三個視覺方塊「肺底／胸膜下優勢」「網狀影、牽引性支氣管擴張」「蜂窩肺」。右欄「NSIP 型態」三方塊「磨玻璃＋細網狀影」「可有牽引性支氣管擴張」「可見相對胸膜下保留」。每欄以純平面抽象肺形標示下肺分布；左用外緣小多層囊狀格，右用內側淡青網點，最外側窄帶可留白。清楚標這只是分布示意，不能畫成真實CT。下方兩個提醒「Probable UIP：無蜂窩肺，需整合其他條件」「UIP 是型態；IPF 需排除已知原因並整合臨床」。不要畫 NSIP 變 UIP 箭頭，不說所有NSIP均有胸膜下保留。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
