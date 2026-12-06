---
publish: false
subspecialty:
  - CV
source_concept: cardiac-amyloidosis
source_concepts:
  - cardiac-amyloidosis
source_sha256: 63491f84219e726644a1574c2dda95c50439cfa5c9563443aa0fc5a824db0a9b
status: image-generated-needs-physician-review
---

# 心臟類澱粉沉積：壁厚與組織特徵

![[summary-graphics/images/remaining-chcv-cardiac-amyloidosis-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/cardiac-amyloidosis]]

## 範圍與圖中文字

- 心室壁增厚、瀰漫性心內膜下或透壁 LGE，可有異常 nulling。[^1]
- native T1 與 ECV 升高；MRI 不能單獨區分 AL／ATTR。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7732807/ ；https://pubmed.ncbi.nlm.nih.gov/33825853/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2018/2018-048]]
- [[questions/2021/2021-348]]

## 圖像讀回 QA

已確認內膜下黃圈與全壁小圖不同、mapping 向上、分型限制明確。未沿用原筆記 PYP 單獨免切片之省略條件說法。待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文心臟MRI概念圖白底深藍青綠，大字。標題「心臟類澱粉沉積：壁厚＋組織特徵」。三欄：第一「心室壁增厚」，抽象短軸厚灰色圓環中間小腔，不寫所有患者皆向心性。第二「瀰漫 LGE」，同一灰心肌圓環沿內緣整圈黃色，旁一小圖全壁黄色，文字「可為心內膜下或透壁；不依單一冠脈分布」。第三「Mapping」，簡潔向上箭頭「native T1 ↑」「ECV ↑」。下方三條「可伴異常 nulling」「整合臨床與其他檢查」「MRI 不能單獨區分 AL／ATTR」。頁腳「訊號示意，非真實MRI｜內容待醫師覆核」。不要PYP單獨免切片或治療流程，不加百分比。
```
