---
source_concept: mr-contrast-agents-liver
source_sha256: 9320fd26263c937aa8710111cd30d2212caad9879c89e2a9b08466423f3884aa
publish: false
review_status: needs-physician-review
name: Liver Imaging Contrast Agents — Uptake Mechanisms
subspecialty:
  - ABD
---

# Liver Imaging Contrast Agents — Uptake Mechanisms

原始概念：[[concepts/mr-contrast-agents-liver]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先問這一期反映哪種分布或細胞

原肝顯影劑比較包含 MRI 與 US，不能只看亮暗。SPIO／Sonazoid 都連到 Kupffer system，但一個使 MRI T2/T2* 背景變暗，一個使 US Kupffer phase 背景變亮；gadoxetate 則由 hepatocytes 攝取。[^1]

| 原藥物 | 攝取／分布 | 原影像效果 |
|---|---|---|
| SPIO | Kupffer cell | 正常肝 T2/T2* 下降；缺少攝取的病灶相對亮 |
| Sonazoid microbubbles | Kupffer cell | Kupffer phase 正常肝均勻高回音，攝取較少處為缺損 |
| Gadoxetate／Primovist／Eovist | Hepatocyte，原稱 OATP1 transporter | HBP 正常肝亮，非肝細胞源／功能較差病灶可暗 |
| Extracellular GBCA | 血管／細胞外間隙，原特別列 sinusoid | 動脈、門脈、延遲的血流動態，無特定 hepatocyte／Kupffer 攝取 |

原2018-320選C「gadoxetate被Kupffer吃掉」為錯，核心是細胞身分而非是否MRI亮。肝膽顯影劑詳細原概念見 [[concepts/hepatobiliary-mri-contrast]]。[^1]

## 相對訊號變化不能直接命名病理

SPIO背景暗，病灶相對亮，不必病灶本身增加訊號；原多數惡性缺Kupffer，FNH等保留細胞可例外。Sonazoid原把Kupffer缺損稱punch-out，但這不是動脈灌注本身；HBP低也可見HCC前病變／轉移等，並非單一疾病專屬。[^1]

細胞外釓的延遲亮只代表原血流與間隙分布，不能誤說已測到肝細胞或網狀內皮功能。[^1]

## 待核對：運輸命名與跨模態來源

原OATP1未精確列亞型，需對應現代命名；extracellular GBCA只寫sinusoid容易漏細胞外間隙。Sonazoid Kupffer缺損與灌注缺損不是同一相位，原用語需核；2006 MRI綜論加CEUS2016是否足以支持全部Sonazoid描述也未逐項查證。病灶缺細胞的典型反應不應當良惡性保證。

## 回顧

先辨模態與phase，再辨分布／攝取細胞，最後才解釋病灶相對背景為何亮或暗。[^1]

## 原有考點（原樣保留）

原考點保留供比對；若與上方待核對區相關，仍待醫師與原始來源覆核。

> [!note] 考點：肝臟對比劑敘述何者「錯誤」？
> **Gadoxetate disodium（Primovist）被Kupffer cell攝取，於MRI呈高訊號（C）**——實際上Primovist由**肝細胞**經**OATP1**攝取，非Kupffer cell。SPIO由Kupffer cell攝取呈MRI低訊號(A對)、Sonazoid由Kupffer cell攝取呈超音波高回音(B對)、細胞外釓對比劑分布於肝竇呈MRI高訊號(D對)皆為正確描述。[^1]

## 原有參考來源（原樣保留）

[^1]: Gandhi SN, Brown MA, Wong JG, Aguirre DA, Sirlin CB. *MR contrast agents for liver imaging: what, when, how*. RadioGraphics 2006;26(6):1621-1636（2018 交換考題詳解 p.223 引用；Tier 1 期刊）；另引用 *LI-RADS CEUS 2016*。SPIO/Sonazoid由Kupffer cell攝取；Gadoxetate由肝細胞經OATP1轉運蛋白攝取（非Kupffer cell）；細胞外釓對比劑分布於肝竇。

## 原有題目（原樣保留）

> [!question]- Which of the following statement regarding to contrast medium used in liver imaging is false? (2018-320)
> **Gadoxetate disodium (Primovist) uptake by Kupffer cells, high signal on MRI（C）**——實際上由肝細胞經OATP1攝取，非Kupffer cell。[^1]

## 考題

```dataview
list from #交換 where contains(concepts, "mr-contrast-agents-liver")
```
