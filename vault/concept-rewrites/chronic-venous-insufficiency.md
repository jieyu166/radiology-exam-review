---
source_concept: "[[concepts/chronic-venous-insufficiency]]"
source_sha256: ffc176636012af3569a7696c284b2f67d840db535b0d79f428e32b10ff4af950
name: Chronic Venous Insufficiency (CVI)
subspecialty:
  - CV
publish: false
review_status: needs-physician-review
---

# Chronic Venous Insufficiency (CVI)

原始筆記：[[concepts/chronic-venous-insufficiency]]

> [!info] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用與考題，未逐項重新查證；下列來源中的既有「accessed／實際查證」日期屬原稿紀錄，不代表本輪已開啟。此次僅重整與忠實改寫，不新增醫學來源。

## 從外觀變化追到逆流或阻塞

CVI是靜脈功能異常造成水腫、皮膚變化或潰瘍。這篇先記臨床表型，再以duplex定位，近端看不清時才補進階影像，最後用CEAP共同描述。[^1][^2]

## 第一步：外觀提示問題，不能替代病因

原稿列水腫、皮膚硬化與色素沉著（dermatosclerosis）、corona phlebectatica、濕疹及已癒合／活動潰瘍。靜脈疾病部分族群盛行可達80%，有潰瘍或營養性皮膚變化的顯著慢性病約人口1–10%；兩者分母與嚴重程度不同。[^1][^2]

## 第二步：duplex找功能異常的節段

Duplex是原稿逆流及阻塞的第一線／gold standard。Valsalva或擠壓釋放誘發後量reflux duration，逐一記大／小隱靜脈與穿通支不全節段，作介入規劃依據；本原稿沒有指定秒數，不在此補上。[^2]

## 第三步：中央阻塞須確認壓迫方向

懷疑髂靜脈／IVC阻塞或May-Thurner而US不足時，原列CTV／MRV或靜脈攝影。[[concepts/may-thurner]]的典型方向是右髂總動脈壓左髂總靜脈，靜脈夾在動脈與L5間，不要把左右或動靜脈對調。[^2]

## 回顧：描述與治療規劃分層

原稿以C2–C6表型引導影像深度，再依病因、解剖與逆流／阻塞規劃內科、血管內或手術。[[concepts/ceap-classification]]詳列C0–C6四軸與2020更新；共同分類不能取代實際duplex證據。[^2]

## 待核對區

- 原把各種慢性靜脈疾病80%盛行與CVI並述，需核對族群／定義；CEAP臨床分級不應單獨決定影像深度，May-Thurner影像壓迫亦須臨床相關性。

### 參考來源

[^1]: Vascular Medicine: A Companion to Braunwald's Heart Disease, 2nd ed., 2013, p652
[^2]: **Tier 1** Carman TL, Al-Omari A. *Evaluation and Management of Chronic Venous Disease Using the Foundation of CEAP*. Curr Cardiol Rep 2019;21(10):114（據 PubMed，DOI [10.1007/s11886-019-1201-1](https://doi.org/10.1007/s11886-019-1201-1)；實際查證 accessed 2026-07-04）——回顧以 CEAP 為基礎的慢性靜脈疾病評估與處置，說明系統性臨床評估搭配雙功能超音波（必要時進階影像）以判定反流／阻塞，並據病因、解剖與病理生理選擇內科或血管內／手術治療。原「Radiopaedia／教科書」弱來源已由本次 DOI Tier 1 查核升級。

## 考題
```dataview
list from #交換 where contains(concepts, "chronic-venous-insufficiency")
```

> [!question]- 相關考題
> ```dataview
> TABLE WITHOUT ID file.link AS "概念卡", concepts AS "概念"
> FROM "vault/cards"
> WHERE contains(concepts, this.file.name)
> ```
