---
publish: false
subspecialty:
  - CV
source_concept: lv-hypertrophy-ddx
source_concepts:
  - lv-hypertrophy-ddx
source_sha256: 6731eb1a3b25e91261c215ea10187fbf40286bb90af3ab20406b982d3206d3a1
status: image-generated-needs-physician-review
---

# 左心室壁增厚：常見 DDx

![[summary-graphics/images/remaining-chcv-lv-hypertrophy-ddx-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/lv-hypertrophy-ddx]]

## 範圍與圖中文字

- 比較 HCM、高血壓性心臟病、Fabry 與類澱粉沉積的形態／LGE／mapping。[^1]
- T1 低需考慮 Fabry 及鐵沉積，搭配 T2*；影像型態有重疊。[^1]

## 來源查核

[^1]: https://pubmed.ncbi.nlm.nih.gov/29500729/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC7732807/ ；https://pmc.ncbi.nlm.nih.gov/articles/PMC4659152/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2018/2018-371]]

## 圖像讀回 QA

四欄文字已讀回，未用永遠或唯一；Fabry 藍色區僅部位示意，非高低MRI訊號。類澱粉黃環在內緣。待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文醫學比較圖，白底青綠深藍，標題「左心室壁增厚：常見 DDx」。四個並排卡：1「HCM」小圖不對稱厚壁圓環，文字「常不對稱」「LGE：肥厚區中層斑片」；2「高血壓性心臟病」均勻厚壁圓環，文字「常向心性」「結合血壓與負荷」；3「Fabry disease」厚壁圓環，文字「native T1 常降低」「可見下側壁 LGE」；4「類澱粉沉積」厚壁圓環內緣全圈黄色，文字「native T1、ECV 常升高」「瀰漫心內膜下／透壁 LGE」。全部是平面圖樣，不是真實MRI。底部提示「型態有重疊；mapping 須依本地參考值」「T1 低亦應考慮鐵沉積，搭配 T2*」。頁腳「概念比較示意｜內容待醫師覆核」。不要說HCM只能某一型，Fabry永遠低T1，或高血壓永遠沒有LGE。不給治療或數字。
```
