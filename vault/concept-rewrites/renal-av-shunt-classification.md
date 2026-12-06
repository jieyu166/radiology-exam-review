---
source_concept: renal-av-shunt-classification
source_sha256: 421f18e44aa708d8835f2bced5e788465b35b44747526e10240651df9882f8e7
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/renal-av-shunt-classification]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# 腎AV shunt：先找分流構造，再對照創傷史

## 閱讀路線

先數供血動脈與引流靜脈，再看它們是直接相接或經過複雜網狀區。這個構造圖，比只記Type I、II、III更能連到栓塞規劃。

## 1. 病史與血管構造是兩條軸線

原稿外傷性renal AV shunt為單一動脈與單一引流靜脈的直接瘻管，常伴pseudoaneurysm。[^1] 這個組合支持原題的traumatic判斷，但原文把它稱成「即定義為外傷性」過強：同篇nontraumatic Type I也有單一動脈至靜脈，不能只靠血管數目反推已發生外傷。

## 2. 非外傷性分類：從單點走向網狀

| 原分類 | 供血端 | 分流及引流端 |
|---|---|---|
| Type I | 單一或少數動脈 | 直接進單一擴張引流靜脈 |
| Type II | 多條小動脈 | 匯入單一擴張引流靜脈／較大靜脈囊 |
| Type III | 多條供血動脈 | 小動脈、小靜脈間多重分流，複雜nidus，通常多條引流靜脈 |

以上沿用原RadioGraphics題目來源。[^1] I與II的重點是供血端數目與匯入方式；III則不能簡化成單一匯聚點。

## 3. 分類的用途是讓處理目標明確

原稿將構造連到經導管栓塞：單純瘻管與複雜網狀分流需不同進路、栓塞目標及材料考量。原文沒有列具名栓塞劑或適應症，本輪不自行補成操作處方。

## 覆核範圍

未新增醫療事實；保留分類、原引用及Dataview。需核對原研究完整分類與外傷判定條件，不能把歷史題目摘要當已重新讀過全文。


### 原筆記參考來源（原樣保留）

[^1]: *Renal Arteriovenous Shunts: Clinical Features, Imaging Appearance, and Transcatheter Embolization Based on Angioarchitecture.* RadioGraphics 2016;36:page 586（2018 交換考題詳解 p.87 引用；Tier 1）。外傷性呈單一動脈-單一引流靜脈直接瘻管，常合併假性動脈瘤；非外傷性依供血動脈數目與引流複雜度分 Type I（單/少數動脈對單一擴張引流靜脈）、Type II（多條小動脈對單一擴張引流靜脈）、Type III（多重動靜脈分流形成複雜血管網）。


## 考題
```dataview
list from #交換 where contains(concepts, "renal-av-shunt-classification")
```
