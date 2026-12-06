---
name: Facial Bone Fracture Complications
subspecialty:
  - NR
source_concept: "[[concepts/facial-fracture-complications]]"
source_sha256: c583d547af5a057f49001b64866f946648e779f375dfb4c0a4f3b449a9e5efd6
publish: false
review_status: needs-physician-review
---

# Facial Bone Fracture Complications

原始筆記：[[concepts/facial-fracture-complications]]

> [!warning] 教學式改寫草稿・待醫師覆核
> 本文沿用原稿引用，未逐項重新查證。來源中的查閱日期與「已讀」紀錄屬原稿紀錄，不代表本輪查證。原稿疑義另列；題目與圖片保留原樣。

> [!info] Summary 圖・待醫師覆核
> ![Summary 圖：眼眶外傷：SOFS vs orbital apex syndrome](https://img-hosting.jieyu166.workers.dev/i/wEr2LIp.png)
> [開啟原尺寸圖片](https://img-hosting.jieyu166.workers.dev/i/wEr2LIp.png)
>
> 教學摘要圖，內容仍待醫師覆核。

## 沿骨折線追通道，才能預測神經風險

顏面 CT 不只數骨折，要逐一追上眶裂、視神經管、眶底／眶下管及下頜管，並看通道內碎片與血腫。影像提示受累風險，仍要和實際神經、視覺症狀相對照。[^1]

## 1. SOFS 與 orbital apex syndrome 差在視神經

| 症候群 | 原稿通道與神經 | 對應表現 |
|---|---|---|
| Superior orbital fissure syndrome | SOF，**III、IV、V1、VI** | 眼肌麻痺、上眼瞼下垂、瞳孔擴大、前額感覺喪失 |
| Orbital apex syndrome | SOF 加 optic canal，另含 **II** | 前述眼球運動／感覺問題加視力喪失 |

因此 orbital apex syndrome 不是只有 optic nerve 損傷。原稿以骨折同時延伸兩通道解釋外傷病例，不能把可見骨折當成所有臨床症候群的必需條件；視力威脅是需及早辨識與緊急處置的情境。[^1]

## 2. 感覺變化也能回推骨折通道

眶底 blowout／顴上頜複合骨折通過 infraorbital canal，可傷 **V2 的 infraorbital nerve**，造成同側臉頰、上唇、鼻翼感覺下降；同時看眼外肌嵌頓與眶內容物下疝。[^1]

下頜骨折若經 **mandibular canal**，可影響 **V3 的 inferior alveolar nerve**，對應同側下巴與下唇麻木。報告寫清骨折與管道關係，比只列「下頜骨折」更能傳達神經風險。[^1]

## 回顧與覆核界線

SOF 看 III／IV／V1／VI，apex 再加 II，眶下管與下頜管分別接 V2／V3。原稿的症候群是臨床與解剖整合，不把影像通道骨折直接等同每條神經皆受傷。原查詢的 vault/cards 與連結條件逐字保留，未改搬移後的查詢語意。

### 參考來源（原定義保留）

[^1]: Winegar, B.A., Murillo, H. & Tantiwongkosi, B., 2013. Spectrum of Critical Imaging Findings in Complex Facial Skeletal Trauma. RadioGraphics, 33(1), pp.3-19.

## 考題
```dataview
TABLE WITHOUT ID
  file.link AS 題目,
  answer AS 答案
FROM "vault/cards"
WHERE contains(concepts, [[facial-fracture-complications]])
SORT file.name ASC
```
