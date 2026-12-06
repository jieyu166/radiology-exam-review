---
name: Malignant Melanoma (Head) — MRI Signal Patterns
subspecialty:
  - NR
  - H&N
source_concept: "[[concepts/head-melanoma-mri-signal]]"
source_sha256: 3adb3b673106ca0146858dd40ff7200063210ed4a86376c82689206f9c4dfd9b
publish: false
review_status: needs-physician-review
---

# Malignant Melanoma (Head) — MRI Signal Patterns

原始筆記：[[concepts/head-melanoma-mri-signal]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用，未逐項重新查證。來源中的查閱日期與「已讀」紀錄屬原稿紀錄，不代表本輪查證。原稿疑義另列；題目與圖片保留原樣。

> [!info] Summary 圖・待醫師覆核
> ![Summary 圖：Melanoma：Melanotic vs amelanotic](https://img-hosting.jieyu166.workers.dev/i/dvfyv7L.png)
> [開啟原尺寸圖片](https://img-hosting.jieyu166.workers.dev/i/dvfyv7L.png)
>
> 教學摘要圖，內容仍待醫師覆核。

## 先分清楚：T1亮，可能來自黑色素，也可能來自血

頭部melanoma的MRI可先比較melanotic與amelanotic兩組訊號，再加入出血因素。這篇最重要的不是背所有melanoma都T1高，而是理解黑色素少時，影像可以像一般軟組織腫瘤。[^1][^2]

## 第一步：黑色素相關訊號的兩種模式

| 原稿分類 | 原稿組織門檻 | 典型T1 | 典型T2 |
|---|---|---|---|
| Melanotic | 黑色素細胞 **>10%** | 高 | 低 |
| Amelanotic | **<10%** | 低至等 | 高至等 |

原稿以黑色素的穩定自由基／順磁性，解釋T1與T2同時縮短；並稱melanotic為「唯一一致可靠MR表現」。這是典型模式的描述，不能理解成影像能無誤測量黑色素比例。10%的測量定義及恰等於10%如何歸類，原稿未交代，待核對。[^1][^2]

## 第二步：為什麼沒有典型訊號仍不能排除？

Amelanotic的T1低至等、T2高至等，屬非特異表現，要結合病史、增強及出血傾向。原稿說腦轉移中僅約 **25%** 屬melanotic；此為特定來源比例，不是可套用所有頭頸或原發病灶的固定數字。[^2]

## 第三步：把出血納入同一張影像

Melanoma是原稿列出的典型出血性轉移。血產物也可能造成T1高／T2低，因此這個組合不能單獨區分黑色素與出血；血液訊號還與階段有關，原稿的「兩者皆如此」需要限制語境。SWI／GRE可找含鐵血黃素等易感性線索作輔助，不能單憑它精確分離所有成分。[^2]

若多發T1高訊號結節伴出血，原稿將melanoma與**絨毛膜癌、腎癌、甲狀腺癌**等出血性轉移並列。已有melanoma病史時，典型模式能提高診斷方向的可信度，但仍不是單一訊號確診。[^2]

## 原題修正與待核對

原稿記錄2017-313官方最初標B、後改 **C為偽**：amelanotic的T2應為**高至等**，不是低。原題與原考點提醒原樣保留；這是原稿的更正紀錄，本輪未重新查官方版本。[^1][^2]

需覆核的是10%組織分類定義、25%分母，以及「唯一可靠」「血產物皆T1高/T2低」等過度一致化的說法。

## 回顧

Melanotic先記T1高／T2低，amelanotic則T1低等／T2高等；再加問有沒有出血。如此一來，就不會因少了經典訊號而漏掉amelanotic，也不會把每個T1亮點都歸給黑色素。

## 原稿考點提醒（保留原文）

> [!note] 考點：關於頭部惡性黑色素瘤，何者敘述「為偽」?
> ⚠️ 官方原答案 B、後更正為 **C 為偽**——Amelanotic pattern 於 T2WI 應呈**高-等訊號**，而非「低訊號（low signal intensity）」。含 melanotic 與 amelanotic 兩型態（A，真）、melanotic pattern 於 T1WI 呈高訊號（B，真，黑色素順磁效應）皆為正確敘述。[^1][^2]

### 參考來源（原定義保留）

[^1]: 官方 2017 詳解；Ref: RadioGraphics 2001;21(3):625-639（題目所引）——melanotic pattern T1 高/T2 低（黑色素順磁效應）；amelanotic pattern T1 低-等/T2 高-等。
[^2]: Gaillard F, et al. *Intracranial metastatic melanoma*. Radiopaedia, rID-4935, DOI 10.53347/rID-4935（引 Isiklar AJR 1995）——melanoma 轉移分 melanotic（>10% 黑色素細胞）與 amelanotic（<10%）；**僅 melanotic 提供一致可靠 MR 表現（T1 高、T2 低）**、amelanotic 非特異；黑色素/血產物皆致 T1 高/T2 低；腦轉移中僅約 25% 為 melanotic。

## 題目
> [!question]- Which statement of malignant melanoma in the head is wrong? (2017-313)
> ⚠️ 官方原答案標示 B、後更正為 **C 為偽**——Amelanotic pattern 於 T2WI 應呈**高-等訊號**（非「低訊號」）。含 melanotic 與 amelanotic 兩型態、melanotic pattern 於 T1WI 呈高訊號（黑色素順磁效應）皆為真。[^1][^2]

## 考題
```dataview
list from #交換 where contains(concepts, "head-melanoma-mri-signal")
```
