---
source_concept: ionizing-radiation-type-classification
source_sha256: 56da9acc2fc93829722aefac3b6a332c49d320086d4b65e3096fd4359a79fb2f
publish: false
review_status: needs-physician-review
name: Ionizing Radiation — Particle vs Electromagnetic Wave Type
subspecialty:
  - Physics
---

# Ionizing Radiation — Particle vs Electromagnetic Wave Type

原始概念：[[concepts/ionizing-radiation-type-classification]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先辨認題目在問哪一套分類

游離輻射可以依「粒子型／電磁波型」分類，也可以依「直接／間接游離」分類。這是兩個不同問題：中子是粒子型，卻屬間接游離；X 光與 γ 是電磁波型，也屬間接游離。不要把粒子型直接等同直接游離。[^1][^2]

## 第一套：看輻射的型態與來源

原粒子型包含 α、β、中子、質子，藉足夠動能或原文所稱電位能使物質游離，也可涉及制動輻射。電磁波型包含 X 光與 γ，把能量傳給物質造成激發、游離。X 光的來源是核外電子躍遷／制動輻射，γ 來源是核衰變；本題以這個來源差別辨認，並非以能量高低分類。[^1]

原題 A 將 X-ray 與 γ-ray 的相同電磁波本質接成「粒子型」，因此為錯。這裡的粒子型是題目給的分類名稱，不是要否定光子描述。[^1][^2]

## 第二套：看是否先要產生帶電次級粒子

帶電粒子如 α、β 可直接碰撞造成游離。光子與中子不帶電，需要先與物質作用產生帶電次級粒子，再由它們造成游離；這就是間接游離。[^2]

原光子作用列 photoelectric、Compton、pair production，游離多經次級電子完成；中子多來自核反應，經與氫核作用、反衝等途徑間接游離。不要把所有作用機制都不加區分地分配給每種輻射。[^1][^2]

## 防護權重是第三個層次

ICRP 103 的原資料列 radiation weighting factor：光子／電子 1、α 20、質子 2、中子依能量約 2.5–20。Equivalent dose 是 absorbed dose 乘相應 w_R；effective dose 再考慮 tissue weighting factor。這些係數描述防護計算中的輻射生物效應差異，不改變前述直接／間接分類。[^3]

## 待核對：避免把簡化語句當完整物理定義

原文稱電磁波「純粹為能量、非粒子」，本題應限定為指定分類，不能延伸成否定光子。原腳註又將 α／中子都稱「密集直接游離」，與中子間接游離的分類衝突，應區分次級帶電粒子的密集沉積。中子 w_R 範圍與動能／電位能用語保留原資料，尚未重新核完整公式與章節。

## 回顧

先問型態，再問是否帶電並直接游離；最後才談劑量權重，中子正好提醒三者不能混為一談。[^1][^2][^3]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：游離輻射型態分類，何者敘述為非？
> **X-ray 與 γ-ray 型態上完全相同、屬粒子型游離輻射（A）為錯誤**——X 光與 γ 本質皆為電磁波（僅來源不同），屬**電磁波型**，並非粒子型。粒子型藉粒子動能/電位能致游離、電磁波型藉能量傳遞致激發游離、中子不帶電多由核反應產生屬間接游離輻射，皆為正確。[^1][^2]

## 原有參考來源（原樣保留）

[^1]: 官方 2020 詳解；Ref: 原子、輻射、與輻射防護, Ch.3, p.75（題目所引）——分粒子型（帶電粒子動能/電位能）與電磁波型（能量傳遞致激發游離）；X 光與 γ 本質皆電磁波、僅來源不同（核外躍遷/制動 vs 核衰變）。
[^2]: Weerakkody Y, et al. *Ionizing radiation*. Radiopaedia, rID-59177, DOI 10.53347/rID-59177（輔助來源）——**直接游離＝帶電粒子（α、β）**；**間接游離＝不帶電之 X 光/γ 與中子**（X 光/γ 經二次電子、Compton/光電；中子經與氫核作用），佐證直接/間接分類與 X 光/γ 之電磁波本質。
[^3]: **Tier 1（權威一手）** ICRP. *The 2007 Recommendations of the International Commission on Radiological Protection. ICRP Publication 103*. Ann ICRP 2007;37(2-4):1-332（據 PubMed，DOI [10.1016/j.icrp.2007.10.003](https://doi.org/10.1016/j.icrp.2007.10.003)；實際查證 accessed 2026-07-04）——放射防護體系基準；定義 **radiation weighting factor（w_R）反映不同輻射型態之相對生物效應：光子與電子 w_R=1、α 粒子 w_R=20、質子 2、中子依能量 2.5-20**（equivalent dose = w_R × absorbed dose），高 LET（α/中子）密集直接游離故權重高；另以 tissue weighting factor 求 effective dose。佐證粒子型（帶電高 LET）vs 電磁波型（光子 w_R=1）之防護意涵。原「官方/Radiopaedia」弱來源已由本次 ICRP 權威一手來源查核升級。

## 原有題目（原樣保留）

> [!question]- 關於游離輻射的型態，可分為粒子型及電磁波型游離輻射，在此一分類下，以下敘述何者為非? (2020-338)
> **X-ray 與 γ-ray 型態上完全相同，具高度穿透能力，為粒子型游離輻射（A）為錯誤**——X 光與 γ 本質皆為電磁波（僅來源不同），屬電磁波型，非粒子型。[^1][^2]

## 考題

```dataview
list from #交換 where contains(concepts, "ionizing-radiation-type-classification")
```
