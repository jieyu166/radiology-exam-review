---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-24
source_concept: synovial-bursa-communication
source_sha256: fcc5d98abe391388d59267f6cc5bde013156c5eff557b337e87b080817add8d7
generation_method: builtin-imagegen
---

# 滑囊相通：膝與肩不能一概而論

![[summary-graphics/images/batch40-20260924-synovial-bursa-communication-v1.png]]

來源與考題：[[concepts/synovial-bursa-communication]]
圖片管理：[[summary-graphics/assets/asset-e0656957a11ce52c]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

已改用連通／分離空間示意，讀回膝部正常連通與肩部通常不相通。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: 期刊回顧（J Clin Imaging Sci）：suprapatellar plica 於胎兒第 5 月穿孔形成 suprapatellar bursa 與膝關節相通，發生於約 85% 成人。Chatra PS. *Imaging of the Bursae*. J Clin Imaging Sci. 2011;1:22.（accessed 2026-06-29，clinicalimagingscience.org/imaging-of-the-bursae/）
[^2]: 期刊/教科書級：gastrocnemio-semimembranosus 囊約 30–50% 成人與膝關節腔相通、呈單向球-閥機制（屈開伸閉），為 Baker（popliteal）囊形成基礎；常反映關節內病變，破裂可致 pseudothrombophlebitis。綜整自 *Imaging of the Bursae*（J Clin Imaging Sci. 2011;1:22）與 popliteal cyst 回顧（Frush TJ, Noyes FR. *Popliteal cysts: a current review*. Sports Health/相關回顧，PubMed PMID 25102502；accessed 2026-06-29）。
[^3]: 期刊級：iliopsoas（iliopectineal）bursa 為髖周最大滑囊（出現率約 98%），約 15% 正常經 pubofemoral-iliofemoral 韌帶間缺口與髖關節相通。Van Dyke JA, Holley HC, Anderson SD. *Review of iliopsoas anatomy and pathology*. RadioGraphics. 1987;7(1):53-84；交叉比對 *Imaging of the Bursae*（J Clin Imaging Sci. 2011;1:22）。
[^4]: 教科書/造影標準：SASD bursa 正常不與盂肱關節相通；關節造影或 MR-arthrography 上對比劑/液體由關節進入 SASD 囊＝旋轉肌袖全層撕裂之傳統診斷標準（須注意 SASD 與 subcoracoid 囊相通之偽陽性陷阱）。綜整自肩部 CT/MR 關節造影回顧與 *Imaging of the Bursae*（J Clin Imaging Sci. 2011;1:22；accessed 2026-06-29）。
[^5]: 標準 MSK 解剖：olecranon bursa 為皮下獨立滑囊、正常不通肘關節；pes anserine bursa 正常不與膝關節相通（與 suprapatellar/腓腸-半膜囊不同）。依標準解剖與 *Imaging of the Bursae*（J Clin Imaging Sci. 2011;1:22）判定。
[^6]: University of Michigan Medical School, musculoskeletal quiz（2018 交換考題詳解 p.267 引用；Tier 2/3 教學資源）。subscapular bursa為盂肱關節腔之正常延伸，經關節囊纖維層開口與關節腔相通；肩關節造影對比劑流入此囊屬正常，非cuff tear徵象。

## 精確生成提示詞

```text
Create one professional Traditional Chinese radiology teaching Summary infographic, 16:9 landscape, opaque white background, navy headings and teal accents, large legible text, generous margins. Use clean conceptual illustrations, not fake patient scans. Do not add clinical claims, citations, invented source names, numerical thresholds or decorative molecular structures. Title exactly「滑囊相通：膝與肩不能一概而論」. Content and visual specification: Two topology panels no joints anatomy. Left「膝關節 ↔ 髕上陷凹」blue connected reservoirs, label「常為正常延伸」. Right「盂肱關節」and「SASD 滑囊」separate reservoirs with barrier labeled「正常不相通」. Bottom「肩部異常相通時評估全層 cuff tear；仍需排除造影陷阱。」No absolute diagnosticclaim. Footer exactly「教學示意圖｜待醫師覆核」. All anatomy schematics must be simplified and accurate; prefer relationship diagrams to uncertain realistic anatomy.
```

## 圖像修正提示詞

```text
Edit this infographic to correct the identified error. Keep Traditional Chinese, 16:9 opaque white background, navy/teal style. Remove BOTH detailed shoulder/knee anatomy drawings. Replace left with two abstract blue reservoirs connected by an open channel, labelled 膝關節腔 and 髕上囊. Replace right with two separate unconnected reservoirs labelled 盂肱關節 and SASD bursa. No connection on right. Label 連通關係示意. Preserve existing core text. Footer exactly 教學示意圖｜待醫師覆核. Do not add extra claims.
```
