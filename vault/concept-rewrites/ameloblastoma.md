---
source_concept: ameloblastoma
source_sha256: 35acbb17a9271ac277255bf145eb1732701c5144430e2552ba68647b4371d188
publish: false
review_status: needs-physician-review
---

原筆記：[[concepts/ameloblastoma]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 原文引用與考題保留；本輪重新查證範圍另列於文末。未逐項重新核實的原主張不可視為已驗證。

# Ameloblastoma：定位與局部侵襲比「肥皂泡」更完整

先定位後段下顎，再看單房／多房、皮質骨與牙根，最後界定軟組織範圍。原稿核心是**組織學良性，仍可局部侵襲及復發**；不要讓「良性」二字遮住術前範圍評估。[^1][^2]

## 先定位：mandible，而非直接背全口腔排名

原稿典型在下顎後段 body／angle／ramus、臼齒區，約80%；另一來源系列下顎97.4%，皆骨內病灶。這些比例分母不同，不能把單一系列數字當全球所有病人的固定分布。[^1][^2]

原文「最常見齒源性腫瘤」「某系列約占60%」與「上顎最常見為odontoma」均保留供覆核；目前主要新引文是兒童／青少年機構研究，尚未核對這些排名的族群與分類。

## 透亮外觀不等於組織型

全景片可見單房或多房透亮病灶；soap bubble／honeycomb 是多房型的典型描述。原稿也提醒實質型可呈單房，unicystic 型可呈多房，因此不能憑 X 光外觀一一指定組織亞型。[^2]

接著看皮質膨脹、穿破及鄰牙牙根吸收。原稿 DDx 包含 dentigerous cyst、OKC、odontogenic myxoma 與中央性巨細胞病灶，膨脹性生長和牙根吸收作為偏向 ameloblastoma 的線索，但不是單項確診條件。[^2]

## CT／CBCT 與 MRI 各補什麼？

CT／CBCT 在原稿用於皮質穿破、頰舌向膨脹與邊界；MRI 用於實質／囊實混合及軟組織成分，協助和囊腫比較，並供術前範圍與復發追蹤。這些原用途保留，未於本輪重新核讀效能研究。[^2]

## 臨床與復發資料要連著研究條件讀

原文多為無痛、漸進顎骨或顏面腫脹，牙齒鬆動／移位，晚期可變形；切除不足可能復發，原系列約13%。兒童／青少年相對少，原文10–15%，原[^2]256例系列約15%。[^2]

組織型原列實質／多囊與unicystic；後者若囊壁侵犯或壁內增生，原稿稱復發風險不低、可能需比刮除更積極處置。這是原文歷史分類與處置整理，本輪不提供新的治療方式或保證某種手術最適合。[^2]

## 覆核焦點與回顧

先確認下顎後段，再描述房室、皮質與牙根，最後補足軟組織範圍。待核對為排名／比例、兒童研究能否支持成人敘述、13%復發分母與組織型處置；原題為Dataview區塊，完整保留其路徑與查詢。新增來源：無。


### 原筆記參考來源（原樣保留）

[^1]: 2019 交換考詳解。
[^2]: **Tier 1** Bansal S, Desai RS, Shirsat P, et al. *The occurrence and pattern of ameloblastoma in children and adolescents: an Indian institutional study of 41 years and review of the literature*. Int J Oral Maxillofac Surg 2015;44(6):725-731（據 PubMed，DOI [10.1016/j.ijom.2015.01.002](https://doi.org/10.1016/j.ijom.2015.01.002)；實際查證 accessed 2026-07-04）——256 例 ameloblastoma 分析（含文獻回顧）：兒童/青少年約佔 15%，全部為骨內病灶且 97.4% 位於下顎（以 body-angle-ramus 最常見）；放射學上單囊與多囊透亮並存，且實質型可呈單囊、單囊型可呈多囊，外觀與組織型不完全對應。原「官方詳解」弱來源已由本次 DOI Tier 1 查核升級。


> [!question]- 相關考題
> ```dataview
> TABLE WITHOUT ID file.link AS "概念卡", concepts AS "概念"
> FROM "vault/cards"
> WHERE contains(concepts, this.file.name)
> ```
