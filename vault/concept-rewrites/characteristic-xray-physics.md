---
source_concept: characteristic-xray-physics
source_sha256: ba6688530aae42a89cdf88bafbebed6bded46f34eafdbdede6606d2fd061e353
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/characteristic-xray-physics]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# 特性 X 光：先分「能量位置」與「產生數量」

同一條特性 X 光的能量由靶原子兩殼層的結合能差決定。這篇先理解電洞如何被填補，再問 kVp、mA 與靶材各改變什麼，最後區分 X 光管與組織內光電效應的情境。[^1][^2]

## 一、先有內層電洞，才有能階間的躍遷

原稿的 X 光管情境是高速電子撞出靶原子的內層電子，外層電子填補，釋放對應結合能差的光子。因此出現離散**線光譜**，而電子減速產生的 bremsstrahlung 為連續光譜；一般 X 光管可看到連續背景上疊特性尖峰。[^1][^2]

「元素指紋」只比喻能階差的元素特異性，不是說某元素只有一個能量值。原稿例子保留鎢 K 線 **57.98／59.32 keV**、鉬約 **17.5／19.6 keV**，不同線對應不同躍遷，不把兩個數字合成同一條峰。[^1][^2]

## 二、每個控制項影響什麼？

| 原稿控制項 | 影響 | 不改變什麼？ |
|---|---|---|
| 靶元素 | 殼層能階與特性線位置 | — |
| kVp | 入射電子最高能量、是否足以產生特定內層電洞，以及連續光譜與產量 | 固定元素、固定躍遷的特性光子能量 |
| mA／曝光時間 | 電子與光子數量 | 該特性線能量位置 |
| 陰極燈絲材質 | 原稿連到熱電子產生及管電流 | 不是靶元素特性線能量的決定者 |

原稿以鎢 K 殼約 **69.5 keV**說明門檻：電子能量不足以打出 K 電子，就沒有該 K 系特性輻射；它另寫可有 L 線與 bremsstrahlung，L 線也必須有其自身的激發條件，不能不看電壓就說一定產生。kVp 是電壓，電子能量以 keV 描述，兩種單位不能直接混寫。[^1]

## 三、整體光譜與一條峰的位置分開看

原 McCollough 引用將 X 光量概括為與 **tube potential²、tube current、曝光時間、靶原子序**成正比，與**距離²**成反比，另受電壓波形與濾片影響。這是固定條件下的教學近似與量測位置關係，不代表在源頭「產生的總光子數」會因觀察者離遠而減少。[^3]

整體光譜形狀受靶原子序、kVp、濾片、波形影響；尖峰位置則受能階差決定。因此調電壓可改整體光譜，不等於把同一條特性線平移。[^2][^3]

原稿連到乳攝 Mo／Rh 靶及 **Mo–Mo、Mo–Rh、W–Rh** 靶／濾片組合，以特性線與吸收邊調整光譜、取得所需對比。這是原教材的應用例，不是現行所有乳攝設備「常用靶材」的市場描述。[^1]

## 四、為何組織中的光電效應也會出現特性 X 光？

2021-083 的內層電洞是由**入射光子**的光電交互作用造成，不是 X 光管高速電子撞擊；之後外層電子填補、釋放能階差光子的概念相同。原題將其與 Compton 非彈性散射、coherent／Rayleigh 彈性散射，以及電子在核庫倫場中減速的 bremsstrahlung 比較。

因此原稿「特性輻射不單獨存在」應限定在一般 X 光管輸出光譜的教學情境，不能推成所有造成內層電洞的過程都必然伴隨同一種連續背景。[^2]

## 回到原題

2020-200 問能量最相關的因素，答案 C：陽極靶材。2021-083 問光電效應後的 X 光，答案 A：特性輻射。用「電洞來源可不同，躍遷能量由原子決定」連起兩題即可。

### 本輪查證範圍

本篇未新增來源；數字、產量近似與靶／濾片應用沿用原引文。已將距離平方、單位與「不單獨存在」的原句限定情境，仍需教材來源覆核。


### 原筆記參考來源（原樣保留）

[^1]: 官方 2020 詳解；Ref: Bushberg JT, et al. The Essential Physics of Medical Imaging, 3rd ed., Ch.6（題目所引）——特性輻射能量取決於陽極靶元素之結合能；鎢 K 特性輻射 57.98/59.32 keV；乳攝常用鉬靶；kVp 需超過結合能才產生；特性輻射疊於連續 bremsstrahlung 之上。
[^2]: Bell DJ, et al. *Characteristic radiation*. Radiopaedia, rID-25429, DOI 10.53347/rID-25429（輔助來源）——特性輻射為**線光譜、是靶元素之專屬**（電子殼層能階固定）；入射電子能量須大於 K 殼結合能才撞出 K 電子、外層填補釋放等於結合能差之光子；**線光譜疊於連續 bremsstrahlung 之上、不單獨存在**。
[^3]: **Tier 1** McCollough CH. *The AAPM/RSNA physics tutorial for residents. X-ray production*. RadioGraphics 1997;17(4):967-84（據 PubMed，DOI [10.1148/radiographics.17.4.9225393](https://doi.org/10.1148/radiographics.17.4.9225393)；實際查證 accessed 2026-07-04）——高能電子撞擊物質將動能轉為電磁輻射；**兩機制：bremsstrahlung（連續光譜）與 characteristic（特定窄能帶線光譜）**；**X 光『數量』正比於 tube potential²、tube current、曝光時間、靶原子序，反比於距離²，亦受電壓波形（產生器類型）與濾片影響**；**X 光光譜『形狀』受靶原子序、tube potential、濾片、電壓波形影響**——直接佐證特性輻射為靶元素專屬線光譜、kVp/mA 分別調形狀與數量。原「官方/Radiopaedia」弱來源已由本次 RadioGraphics DOI Tier 1 查核升級。


## 題目
> [!question]- X光機產生之特性輻射（characteristic X-rays）光子能量與下列何者最有關? (2020-200)
> **陽極靶材質（C）**——特性輻射能量取決於靶材元素之電子結合能。管電流影響強度、陰極燈絲材質影響熱電子產生、管電壓影響最高能量與連續輻射強度，皆非決定因素。[^1][^2]

> [!question]- X-rays produced following a photoelectric interaction in tissue are best characterized as: (2021-083)
> **A（Characteristic x-rays 特性輻射）**——光電效應中入射光子擊出原子內層（K 殼）電子形成電洞，外層電子躍遷填補，釋放等於兩殼層結合能差之光子，即特性輻射（線光譜）。Compton scatter(B)為非彈性散射、coherent/Rayleigh scatter(C)為彈性散射，皆非內層電洞躍遷產物；Bremsstrahlung(D)為電子受核庫倫場減速之連續輻射，非光電效應產物。

## 考題
```dataview
list from #交換 where contains(concepts, "characteristic-xray-physics")
```
