---
source_concept: microscopic-fat-tumors
source_sha256: 682dcfbfaa111c505df323f9d243c19b6bd7b05d1e04ca105da7922857fb4b31
publish: false
review_status: needs-physician-review
name: Tumors with Microscopic Fat
subspecialty:
  - ABD
---

# Tumors with Microscopic Fat

原始概念：[[concepts/microscopic-fat-tumors]]

> [!warning] 教學改寫草稿・待醫師覆核
> 本次沿用原稿引用，未逐項重新查證。下方來源文字所載的既往查證日期屬原稿記錄，不代表本次重新讀過來源。只借用先建立問題、再逐步解釋的教學方法，不將醫學內容歸於李宏毅。

## 反相掉訊號先代表水脂抵消，不直接等於良性

Chemical-shift MRI 用 IP／OP 比較同 voxel 水脂訊號，原 microscopic／intracellular lipid 可 OP 下降；macroscopic fat 則用 fat saturation 確認。兩者是不同機制，不能把「任何含脂腫瘤都一定整塊 OP 掉」當規則。[^1][^3]

## 腎上腺先看腺瘤，再保留例外

原約70% adenoma 富細胞內脂質，OP 下降可用 adrenal signal intensity index／chemical-shift ratio 量化；原開頭 ASI>20% 高度提示腺瘤，富脂型平掃CT常≤10 HU。但ACC、pheochromocytoma也可少量脂質，仍看大小、邊界、增強與生長，不能僅據掉訊號排除惡性。[^1]

## 肝臟含脂病灶仍要回到形態與動態

HCC可含細胞內脂肪而T1高／OP局部下降；良性局部脂肪浸潤／脂肪肝也會如此。AML、lipoma等巨觀脂肪與 microscopic fat 的臨床意義不同，宜用脂抑與合適序列判斷。[^1][^3]

原 hepatic AML 分 mixed、lipomatous（正文≥70%，另一腳註>70%）、myomatous（≤10%，腳註<10%）、angiomatous。高脂型T1／T2脂肪樣高、脂抑下降，血管成分動脈增強；lipid-poor原可CSI見少量脂肪下降，不代表每個脂少腫瘤必有可量到的抵消。[^2][^3]

## 原題的正常器官比較與 AML 句子分開讀

2021-187原A肝T2低於脾（脾T2較長）、B無脂肪浸潤肝脾IP/OP無明顯差且相近、C正常胰臟T1高（原歸於腺泡水溶蛋白／錳）皆對；D說lipomatous AML無IP/OP signal drop原判錯，並以fat suppression／India-ink混合解釋。這個解釋是否把整塊訊號與邊界抵消混用，必須另核。[^2][^3]

## 待核對：脂抑、OP與India-ink不能互相取代

原「hepatic AML一定掉」「fat suppression掉所以IP/OP無掉為錯」跨越了兩種原理。巨觀純脂肪內部與水脂邊界India-ink不同，原題D需回圖與完整選項；ASI>20%也缺明確公式／序列條件。正常肝脾無脂肪、胰臟T1最亮與錳原因是原概括，不能靠脂肪肝文獻重新認證正常器官全部細節。

## 回顧

先問掉在OP還是脂抑、在整塊還是邊界，再判脂肪類型；含脂只是鑑別線索，仍須整合病灶背景。[^1][^3]

## 原有參考來源（原樣保留）

[^1]: RadioGraphics 2016;36:718；Schieda N et al. Update on CT and MRI of Adrenal Nodules. AJR 2017;208:1206-1217.
[^2]: *Hepatic angiomyolipoma*. Radiopaedia.org rID 17271（DOI 10.53347/rID-17271；實際查證 accessed 2026-07-10）：依脂肪量分 mixed／lipomatous（>70% fat）／myomatous（<10%）／angiomatous；MRI **呈脂肪樣高訊號於 T1 與 T2、脂肪抑制後掉訊號**；偵測 lipid-poor AML 少量脂肪可用 **chemical shift（in-phase/out-of-phase）**——poor lipid-content 者**於 out-of-phase 掉訊號**；動脈期血管成分強化。
[^3]: **Tier 1** Prasad SR, Wang H, Rosas H, et al. *Fat-containing Lesions of the Liver: Radiologic-Pathologic Correlation.* RadioGraphics 2005;25(2):321–331（DOI 10.1148/rg.252045083；正文查證 accessed 2026-07-10）：AML 依脂肪量分類，**lipomatous ≥70% fat**；**AML 常高脂肪含量、T1 高訊號、脂肪抑制影像顯著掉訊號**；chemical shift 之 opposed-phase 於水脂並存 voxel 產生相位抵消而掉訊號；**MR imaging is the most specific imaging technique for demonstration of both microscopic and macroscopic fat**；HCC 含脂時 T1 高訊號、chemical shift 掉訊號。（正常肝/脾/胰臟之相對 T1/T2 訊號為腹部 MR 基礎判讀通則。）

## 原有題目（原樣保留）

> [!question]- Which of the following descriptions about intra-abdominal solid organ is wrong? (2021-187)
> **D（hepatic lipomatous angiomyolipoma shows no signal drop on IP/OP）為錯**——含脂之肝 AML 在脂肪抑制／反相會掉訊號（脂-非脂界面呈 India-ink），故「無 signal drop」錯誤。A（正常肝 T2 低於脾）、B（正常肝與脾在 IP/OP 訊號相近，皆無脂肪）、C（正常胰臟 T1 呈高訊號）皆正確。[^2][^3]

> [!question]- 相關考題
> ```dataview
> TABLE WITHOUT ID
>   file.link AS "概念卡",
>   concepts AS "概念"
> FROM "concepts"
> WHERE contains(concepts, "microscopic-fat-tumors")
> ```

## 考題


