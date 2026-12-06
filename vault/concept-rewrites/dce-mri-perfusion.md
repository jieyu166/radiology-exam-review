---
source_concept: dce-mri-perfusion
source_sha256: c53fc555b17d7ec1a98c78fc8a0ab5dea6203419dbb5dffed0669e5cfc8d92a7
publish: false
review_status: needs-physician-review
name: Dynamic Contrast-Enhanced (DCE) MR Perfusion
subspecialty:
  - Physics
---

# Dynamic Contrast-Enhanced (DCE) MR Perfusion

原始概念：[[concepts/dce-mri-perfusion]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 這條曲線追的是對比劑，不是直接量細胞或氧氣

DCE-MRI 在釓注射前後反覆擷取 3D T1 快速梯度回波，描繪每個位置的時間—訊號強度曲線。釓造成 T1 縮短、訊號上升，因此曲線反映血流帶入及外滲到組織間隙的過程，也就是 perfusion／permeability。[^1][^2]

## 第一步：先讀曲線，再分清半定量與模型參數

上升斜率、達峰時間、wash-in／washout 是動力學表現。Compartment model 可導出 Ktrans、ve、vp；原稿以 Ktrans 反映血流與通透性。可靠 AIF、時間解析度、序列與後處理模型，都會影響量化，所以跨中心數字不能不加校正直接比較。[^1]

## 第二步：同樣叫 perfusion，DCE 與 DSC 的訊號方向不同

| 方法 | 原稿依據及用途 |
|---|---|
| DCE | T1-based，灌流與通透，可作藥動模型，原稿稱相對 DSC 時間解析度較低 |
| DSC | T2*-based susceptibility，腦部 CBV／CBF，常用腦腫瘤／缺血 |
| BOLD／fMRI | 氧合相關機轉 |
| FDG-PET／MRS | 代謝相關機轉 |
| DWI／ADC | 與細胞密度相關的擴散資訊 |

因此原題四選一是 **B，tissue perfusion**；其他方法的對比來源不能互換。[^1][^2]

## 第三步：曲線型態要放回器官與形態

原稿列 type 1 persistent 偏良性、type 2 plateau 居中、type 3 快速增強後 washout 較偏惡性。這是乳房動態判讀的重要比較，仍需形態與其他序列。原來源提乳房 MRI 敏感度 >90%，也需保留研究／適應症背景。[^1][^2]

其他應用包括攝護腺 PI-RADS 的 DCE 分項、腦腫瘤血管通透性及抗血管治療反應。原稿同時列這些應用，不代表同一條曲線分級可照搬每個器官。[^1][^2]

## 待核對：曲線分類與「直接量測」的簡化

原稿把 type 1–3 一起寫為乳房及攝護腺 mpMRI 的判讀，需核對與器官系統一致的規則。DWI 不直接等於細胞密度，BOLD 亦非直接氧濃度讀值；本輪只保留其對比機轉比較，不新增量測能力。訊號曲線到濃度及模型參數的條件也需核對。[^1][^2]

## 原有參考來源（原樣保留）

[^1]: *Dynamic contrast enhanced (DCE) MR perfusion*. Radiopaedia.org（實際查證 accessed 2026-07-06）：DCE 依賴釓對比劑之 T1 縮短效應，於注射前後連續 3D T1 加權取像產生時間-訊號強度曲線，反映對比劑通過組織之灌流／通透；藥動模型可導出 K^trans、v_e、v_p 等區域性參數。另 *Breast MRI*．Radiopaedia.org（accessed 2026-07-06）：DCE-MRI 提供病灶形態與功能（動力學）資訊、乳房 MRI 敏感度 >90%。
[^2]: **Tier 1** Mann RM, Kuhl CK, Moy L. *Breast MRI: State of the Art*. Radiology 2019;292(3):520-536, DOI 10.1148/radiol.2019182947（實際查證 accessed 2026-07-06）：DCE-MRI 為乳房 MRI 判讀核心，動態強化曲線（wash-in/wash-out）反映腫瘤血管灌流與通透性，用以區分良惡性；氧合（BOLD）、代謝（MRS/PET）、細胞密度（DWI）為不同對比機轉。

## 原有題目（原樣保留）

> [!question]- Which of the following is represented by the time-signal intensity curve in dynamic contrast-enhanced magnetic resonance imaging (DCE-MRI)? A:Tissue Oxygenation B:Tissue perfusion C:Tissue metabolic activity D:Tissue cellularity (2022-424)
> **B（關鍵）Tissue perfusion（組織灌流／血管通透）**——DCE-MRI 利用釓對比劑之 T1 縮短效應連續取像，時間-訊號強度曲線描繪對比劑經血流進入並外滲至組織的動力學，代表灌流與通透性（可導出 K^trans）。氧合以 BOLD/fMRI 評估、代謝活性以 FDG-PET/MRS 評估、細胞密度以 DWI/ADC 評估，皆非此曲線所代表。[^1][^2]

## 考題

```dataview
list from #交換 where contains(concepts, "dce-mri-perfusion")
```
