---
name: Elbow Ultrasound Anatomy
subspecialty:
  - MSK
source_concept: "[[concepts/elbow-us-anatomy]]"
source_sha256: f8347b54e8d5bce75ffe6511efb380f202884d1e17bc13b2831726ff27fdac54
publish: false
review_status: needs-physician-review
---

# Elbow Ultrasound Anatomy

原始筆記：[[concepts/elbow-us-anatomy]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用，未逐項重新查證。來源中的查閱日期與「已讀」紀錄屬原稿紀錄，不代表本輪查證。原稿疑義另列；題目與圖片保留原樣。



## 先找二頭肌腱膜下的神經血管

**Lacertus fibrosus＝external bicipital aponeurosis**，原稿從 biceps myotendinous junction 延向前臂內側深筋膜，覆在 **median nerve 與 brachial artery**淺層，協助維持二頭肌腱位置。原題核心是 median nerve，不是 ulnar nerve。[^1][^2]

## 1. 三構造逐一掃描

原高解析 US 框架用 **14–18 MHz 線陣探頭**評估 internal bicipital aponeurosis、distal biceps tendon 與 external aponeurosis。研究包含 **50 具大體肘、44 位健康志願者**，提供參考量測：[^2]

| 結構 | 原稿平均寬／厚 |
|---|---|
| Lacertus fibrosus | **11 mm／0.85 mm**，三者中形態變異最大 |
| Distal biceps tendon | **8.4 mm／2.7 mm** |

平均值不是正常與撕裂的硬切點；腱膜本來薄扁，不能因薄就當缺損。橫掃可見薄高回音帶跨過 median nerve 與 brachial artery。原稿另寫覆蓋屈肌群「深面」，與神經血管淺層的描述需按實際筋膜解剖核對。[^1][^2]

## 2. 腱旁囊狀液體，會把注意力帶到哪裡？

原稿遠端 biceps 由 extrasynovial paratenon 與 bicipitoradial bursa 包覆；正常 bursa 在 US 通常不顯眼。橈骨粗隆旁若見無回音囊狀結構，需考慮 bursal 積液／bursitis 或伴肌腱病變，進一步看完整性。原「只有積液才看得到」與見囊即發炎的絕對程度待核實。[^1]

## 3. 把完整性接回功能

遠端二頭肌腱斷裂原稿常見中年男性用力屈肘的離心收縮，hook test 無法勾到完整肌腱。Lacertus 是否完整影響回縮，原稿也連到急性修補必要性，臨床決策範圍需核實。近端前臂 lacertus 也可壓 median nerve（lacertus syndrome），造成前臂痛、拇指及食指屈肌無力。[^1][^2]

## 回顧與待覆核

先定位腱膜、肌腱與深方 median nerve／動脈，再找 bursa 及撕裂。原層次、平均值使用、bursa 可見性及修補決策泛化均保留覆核。原 Dataview 使用 vault/cards 與 this.file.name，逐字保存，草稿路徑可能影響查詢結果，不擅改原 query。

### 參考來源（原定義保留）

[^1]: 2019 交換考詳解。
[^2]: **Tier 1** Blasi M, De la Fuente J, Pérez-Bellmunt A, Zabalza O, Martínez S, Casasayas O, Miguel-Pérez M. *High-resolution ultrasound in the assessment of the distal biceps brachii tendinous complex*. Skeletal Radiol 2018;48(3):395-404（據 PubMed，DOI [10.1007/s00256-018-3043-0](https://doi.org/10.1007/s00256-018-3043-0)；實際查證 accessed 2026-07-04）——以 50 具大體肘與 44 名健康志願者建立高解析 US 系統性掃查法，量測 internal/external bicipital aponeurosis（lacertus fibrosus）與 distal biceps tendon 之正常寬厚參考值，external bicipital aponeurosis 為形態變異最大之構造。原「2019 交換考詳解」弱來源已由本次 DOI Tier 1 查核升級。

## 考題
> [!question]- 相關考題
> ```dataview
> TABLE WITHOUT ID file.link AS "概念卡", concepts AS "概念"
> FROM "vault/cards"
> WHERE contains(concepts, this.file.name)
> ```
