---
source_concept: "[[concepts/cardiac-mri-lge]]"
source_sha256: 2fa6f76b1fb292de4dbb2e554d3661f3ce5e09bc7412fa7a5e280db0567bd181
name: Cardiac MRI — LGE for Myocardial Scar
subspecialty:
  - CV
publish: false
review_status: needs-physician-review
---

# Cardiac MRI — LGE for Myocardial Scar

原始筆記：[[concepts/cardiac-mri-lge]]

> [!info] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用與考題，未逐項重新查證；下列來源中的既有「accessed／實際查證」日期屬原稿紀錄，不代表本輪已開啟。此次僅重整與忠實改寫，不新增醫學來源。

## 從序列要回答的問題開始

這篇以心肌疤痕／viability為主線：先說LGE如何讓病變與正常心肌分開，再讀分布與壁厚程度，最後排除假影。Cine看室壁運動、功能與EF；resting perfusion看首渡灌流缺損；phase contrast看流速／流量、瓣膜及分流量化。它們各有用途，原稿把LGE列為疤痕評估的核心。[^1]

## 第一步：延遲與歸零一起造成對比

注射釓後約10分鐘、原正文列10–20分鐘，以2D／3D IR或PSIR GRE取像，TI選到正常心肌null。原稿用疤痕細胞外間隙較大、對比劑滯留解釋相對高訊號；因此讀片不只看白色區，也要確認正常心肌是否確實變暗。[^1]

## 第二步：壁層加上冠脈分布

缺血型從subendocardial向外，可至transmural，循冠脈分布。中層或心外膜下則導向非缺血鑑別：心肌炎／sarcoidosis常patchy mid-wall或subepicardial；HCM在肥厚節段及RV insertion point中層；amyloidosis則可瀰漫subendocardial並難以null。最後一項正是「所有非缺血都避開心內膜下」不能當絕對規則的原因。[^1][^2]

## 第三步：區分壁厚比例與透壁這個詞

原稿把LGE厚度>50%連到血運重建後功能恢復機會較低，<50%連到存活心肌較多、較可能恢復；這是原文viability對照。原文另稱>50%「視為transmural」，其術語與門檻混用已列待核對，不能直接把兩者當同義詞。[^2]

## 第四步：先排假影，再連到梗塞

TI不當可使正常心肌未歸零，造成偽陽性或遮住真正病灶。心內膜下線狀高訊號還要分辨slow flow或partial volume，並對照cine室壁變薄及運動異常。原考題的subepicardial強化不能直接當成高度提示MI，應回到第二步的層次與供血區。[^1][^2]

## 回顧：序列分工、分布、程度各做一件事

選LGE是為了疤痕／viability問題；看分布是為了病因鑑別；看壁厚程度是為了功能恢復評估。三者仍要以合適TI與排除假影為前提。[^1][^2]

## 待核對區

- 原「>50%壁厚視為transmural」需核對是否將預後分層門檻誤作透壁定義；原稿沒有處理恰50%與其他恢復影響因素，不作二分確定預測。

- 原「非缺血避開心內膜下」與其amyloidosis例相矛盾；保留所有原分布但不採用全面排除句。原「只有LGE看疤痕」及正常心肌把釓洗掉的說明也屬考題簡化，不應當成其他序列毫無相關資訊或完全清除對比劑。

## 原稿考點（保留原文）

> [!note] 考點：評估心肌疤痕最適合的序列？
> **Late gadolinium enhancement（LGE）**。cine＝功能、perfusion＝灌流、phase contrast＝流速，皆非疤痕。[^1]

### 參考來源
[^1]: *Myocardial viability protocol (MRI)*. Radiopaedia.org（實際查證 accessed 2026-06-17）：viability 評估（myocardial necrosis 與 **myocardial scar tissue**）採 **late gadolinium enhancement**，技術為 2D/3D **IR GRE、PSIR**；缺血性 LGE 依冠脈分布心內膜下→透壁。
[^2]: *A Pattern-based Approach to Assessment of Delayed Enhancement in Nonischemic Cardiomyopathy at MR Imaging*. RadioGraphics 2009;29:89–103（2018 交換考題詳解 p.229 引用；Tier 1 期刊）。心肌梗塞為subendocardial→transmural分布（非subepicardial）；amyloidosis/myocarditis/sarcoidosis可呈patchy delayed enhancement；梗塞區於delayed enhancement MR呈高訊號；enhancement>50%心肌厚度視為transmural，術後功能恢復可能性低。

## 題目
> [!question]- Which is wrong about delayed enhancement in cardiac MRI? (2018-052)
> **Delayed contrast enhancement of the subepicardial myocardium is highly suggestive of myocardial infarction（B）**——心肌梗塞之延遲強化型態為subendocardial（非subepicardial）。[^2]

> [!question]- Regarding MR imaging in the evaluation of myocardial infarction, which of the following is the MOST important technique? (2022-251)
> **D. Delayed-enhancement（LGE）**——延遲取像使梗塞疤痕滯留對比劑呈高訊號、評估 viability；T2＝水腫、perfusion＝灌流、phase-contrast＝流速皆非首選。[^1]

## 考題
```dataview
list from #交換 where contains(concepts, "cardiac-mri-lge")
```
