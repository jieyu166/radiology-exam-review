---
publish: false
status: image-generated-needs-physician-review
source_concept: tumor-ablation
source_concepts:
  - tumor-ablation
source_sha256: 27238d4221d2d5a2201d612b72e6bd20eda852894e24504a144770481c259b10
date: 2026-09-09
---

# tumor-ablation｜概念圖覆核

![[summary-graphics/images/remaining-other-tumor-ablation-v1.png]]

來源：[[concepts/tumor-ablation]]

> [!warning] 待醫師覆核
> AI 教學示意非真實病例；原筆記未修改，未發布。

## 本圖範圍

只畫冷凍冰球與致死邊界核心，不宣稱涵蓋全篇肺肝腎適應症。

## 查核來源

[Lethal isotherms of cryoablation in a phantom study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2762356/)（2026-09-09 公開摘要／段落查核）
模型研究支持可見冰球外緣與致死等溫線不同；距離隨條件變化，避免固定毫米與溫度。

## 圖面 QA

可見冰球外緣與內側致死區清楚分離；沒有固定毫米與溫度門檻。

## imagegen prompt

```text
Landscape scientific medical infographic Traditional Chinese pure white navy teal. Title "冷凍消融｜冰球邊界 ≠ 致死邊界". One large clean diagram of isolated ice ball with pale blue outer circle, smaller darker blue inner zone, and slender cryoprobe. Clearly label outeredge "可見冰球外緣", inneredge "致死低溫區位於更內側". Do not draw tumor unless fully within innerzone. Right 3 short cards "冰球可見，不代表全部組織死亡"; "效果取決於溫度、時間與組織"; "需確認腫瘤與消融邊界的關係". Footer "教學概念圖｜待醫師覆核". No fixed millimeters or degrees, no procedural advice.
```

## 相關題目

- [[questions/2018/2018-326]]
- [[questions/2021/2021-191]]
- [[questions/2021/2021-193]]

