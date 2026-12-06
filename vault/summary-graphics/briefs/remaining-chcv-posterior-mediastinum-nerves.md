---
publish: false
subspecialty:
  - CH
source_concept: posterior-mediastinum-nerves
source_concepts:
  - posterior-mediastinum-nerves
source_sha256: f8cf99e3801c0b7101f0f2449b22412a7ace478ecc4961d835593b065d5ea06a
status: image-generated-needs-physician-review
---

# 胸腔神經：用相對路徑定位

![[summary-graphics/images/remaining-chcv-posterior-mediastinum-nerves-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/posterior-mediastinum-nerves]]

## 範圍與圖中文字

- 膈神經沿心包外側且在肺根前方，迷走神經經肺根後方往食道。[^1]
- 旁脊椎腫塊須檢查椎間孔及椎管延伸。[^1]
- 不將膈神經籠統等同前縱膈分區或認為絕無後方病灶侵犯。[^1]

## 來源查核

[^1]: https://pubs.rsna.org/doi/10.1148/rg.2017160071；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2018/2018-322]]
- [[questions/2021/2021-049]]

## 圖像讀回 QA

已逐張視覺讀回，核心關係與限制清楚，內容待醫師覆核。原筆記 DOI 2017160089 與檢索文章不一致，圖稿採查得的 2017160071；未改原筆記。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文醫師教學圖白底深藍青綠，標題「胸腔神經：用相對路徑定位」。兩欄純抽象側向關係圖，每張橢圓標『肺根』，圖左標前、圖右標後。左欄一條黃色膈神經線在肺根前方下降，文字「Phrenic 膈神經」「肺根前方，沿心包外側」。右欄一條青色迷走神經線在肺根後方下降，文字「Vagus 迷走神經」「肺根後方，往食道周圍」。不要畫整套心臟血管，不用前縱膈後縱膈硬分區。下方文字放大鏡卡「旁脊椎腫塊：檢查椎間孔／椎管延伸」。底部提醒「以實際路徑與腫塊範圍判斷，非絕對排除受侵」。頁腳「相對位置概念示意，非真實病例影像｜內容待醫師覆核」。
```
