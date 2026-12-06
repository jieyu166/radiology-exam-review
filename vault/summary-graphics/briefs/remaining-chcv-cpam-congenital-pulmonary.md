---
publish: false
subspecialty:
  - CH
source_concept: cpam-congenital-pulmonary
source_concepts:
  - cpam-congenital-pulmonary
source_sha256: 1235e4df4d37b543dfd92585ccbe11d3b4ac1111a44d1621aa87491101d84e8d
status: image-generated-needs-physician-review
---

# CPAM：囊實型態與血供

![[summary-graphics/images/remaining-chcv-cpam-congenital-pulmonary-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/cpam-congenital-pulmonary]]

## 範圍與圖中文字

- 先天性肺氣道畸形可呈大囊、小囊或微囊實質樣型態。[^1]
- 產前超音波與 MRI 評估病灶；產後橫斷影像需評估囊實及血供。[^1]
- 注意體循環供血與 sequestration hybrid lesion；影像不能單獨取代病理分型。[^1]

## 來源查核

[^1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC7943705/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC7329781/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目



## 圖像讀回 QA

已逐張視覺讀回：型態示意與診斷限制清楚，未裁切。採 airway malformation 現行名稱，未以影像直接指定病理分型。內容待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射概念圖白底深藍青綠，標題「CPAM：先天性肺氣道畸形」。三個純幾何病灶示意，標「大囊型」「小囊型」「微囊／實質樣」，大小囊圈清楚，無病理Type數字避免暗示CT直接病理分類。下方兩欄「產前：超音波／胎兒 MRI」「產後：評估囊實成分與血供」。最底醒目「找體循環供血：注意合併 sequestration 的混合病灶」「影像型態不等同完整病理分型」。不畫不確定血管走向，不寫必須手術或惡變比例，不給囊直徑閾值。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
