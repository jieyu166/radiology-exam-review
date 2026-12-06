---
publish: false
subspecialty:
  - CV
source_concept: myocarditis-mri
source_concepts:
  - myocarditis-mri
source_sha256: 8f4aca9ecb60da412cad32bd59203a499b0eebb1feff39daad22b27af24b79da
status: image-generated-needs-physician-review
---

# 心肌炎 MRI：2018 Lake Louise

![[summary-graphics/images/remaining-chcv-myocarditis-mri-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/myocarditis-mri]]

## 範圍與圖中文字

- 至少一項 T2 水腫證據與至少一項 T1 損傷證據的組合。[^1]
- LGE 常見非缺血性心外膜下或中層分布，需結合臨床。[^1]

## 來源查核

[^1]: https://www.jacc.org/doi/10.1016/j.jacc.2018.09.072 ；https://pmc.ncbi.nlm.nih.gov/articles/PMC7978026/；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目

- [[questions/2017/2017-190]]
- [[questions/2018/2018-374]]
- [[questions/2020/2020-356]]

## 圖像讀回 QA

逐項讀回 T2／T1 兩框、加號及外層黃色LGE。未將 mapping 固定閾值跨設備套用。原筆記含2009框架及水腫不超過數週的絕對化說法，請醫師同時覆核；原文未改。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
製作繁體中文心臟MRI資訊圖白底深藍青綠，標題「心肌炎 MRI：水腫＋非缺血性損傷」，副標「2018 更新 Lake Louise 架構」。中央兩個大框用加號連接：第一框「至少一項 T2 證據」下面「T2 高訊號或 T2 mapping 升高」，配水滴與抽象心肌圓環，局部青綠水腫。第二框「至少一項 T1 證據」下面「非缺血性 LGE／native T1 升高／ECV 增加」，配抽象心肌圓環，外緣局部黃色LGE。下方卡「典型 LGE：心外膜下或中層，常見下側壁」「須結合臨床，並排除其他病因」。底部小字「mapping 依設備與本地參考值；影像隨病程改變」。頁腳「概念示意，非真實MRI｜內容待醫師覆核」。不寫水腫固定幾週消失，不沿用2009早期增強為必備，不用單一數值確診。
```
