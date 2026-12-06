---
source_concept: mammography-dose-limits
source_sha256: ca3d9f159e21b54e0c33cc29bde96dc2cff8b6a38f566a764970f9c26eed481f
publish: false
review_status: needs-physician-review
name: Mammography Mean Glandular Dose (MGD) Limits
subspecialty:
  - Breast
  - Physics
---

# Mammography Mean Glandular Dose (MGD) Limits

原始概念：[[concepts/mammography-dose-limits]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 先問這個劑量是哪一種測量

原題以標準假體、每張影像的 mean glandular dose（MGD）≤3 mGy 為 ACR／MQSA 限值，並列 2D、DBT 與合併檢查未超過。比較前要先分清假體、單次投照、雙 view 或整套檢查，不能只看一個 mGy 數字。[^1]

## 原研究數值要連同檢查組合保留

原 2-view DBT plus FFDM 平均約 2.0–2.23 mGy，並據此稱 2D、3D、2D＋3D 都在 3 mGy 內。這是原題與研究解說，不足以證明所有患者或所有合併協定都低於同一假體門檻；原陷阱「併用較高不等於必超標」可保留，但不可反轉成「併用必不超標」。[^1]

## 為什麼壓迫與技術參數會影響讀值

原 MGD 受壓迫厚度、腺體密度、kVp／target-filter、AEC 影響。適當壓迫減少厚度與散射，可兼顧劑量及品質；synthesized 2D／C-view 從 DBT 資料重建，原可取代額外 FFDM 以避免兩次取得的劑量相加。[^1]

## 待核對：MGD 定義與法規比較有重大疑義

原把 MGD 稱為「等效吸收劑量、非器官劑量」混合劑量概念；需核正確量定義，不能只用名稱判斷。3 mGy 的法規機關、標準假體條件及每 view／每 acquisition 的適用，亦不能由 2013 篩檢研究直接認證。2.0–2.23 mGy 是否為 combined 總量或單模態、2-view 分母為何，必須查原表；本文保留原主張但不提供合規結論。

## 回顧

劑量比較先對齊量定義、假體及投照數，再評估壓迫、AEC 與合成 2D 的技術選擇；單一平均值不能證明整體協定合規。[^1]

## 原有參考來源（原樣保留）

[^1]: 2019 交換考詳解；Comparison of digital mammography alone and digital mammography plus tomosynthesis in a population-based screening program. Radiology 2013;267:47-56。

## 考題

```dataview
list from #交換 where contains(concepts, "mammography-dose-limits")
```
