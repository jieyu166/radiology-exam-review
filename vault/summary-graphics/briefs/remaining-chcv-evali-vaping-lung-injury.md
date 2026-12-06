---
publish: false
subspecialty:
  - CH
source_concept: evali-vaping-lung-injury
source_concepts:
  - evali-vaping-lung-injury
source_sha256: 2d1fbe8f744afe536d5a345edbae06f62a68ffdb0db6c7768950aac0b2bac560
status: image-generated-needs-physician-review
---

# EVALI：暴露史與排除性診斷

![[summary-graphics/images/remaining-chcv-evali-vaping-lung-injury-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/evali-vaping-lung-injury]]

## 範圍與圖中文字

- 須有電子煙或 vaping 暴露史並排除感染等其他原因。[^1]
- 雙側 GGO 常見，可伴胸膜下保留；OP 樣型態常見但表現多樣。[^1]
- 影像非特異，不能單憑 subpleural sparing 確診。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC8546241/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2020/2020-206]]

## 圖像讀回 QA

已逐張視覺讀回，圖文未裁切，核心分布與限制清楚；示意非真實病例，內容待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射概念圖白底深藍青綠，標題「EVALI：電子煙／vaping 相關肺損傷」。左侧簡單平面肺形，內部淡灰藍磨玻璃區、最外側窄帶保留白色，標「雙側 GGO」「可有胸膜下保留」。右側三卡「確認 vaping 暴露史」「OP 樣型態常見」「其他急性肺損傷型態亦可能」。底部醒目大框「排除性診斷：須排除感染與其他病因」「影像與胸膜下保留均非特異」。不使用年齡或暴露比例、BAL比例、治疗，不畫真實CT，不用傷害性電子煙美化。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
