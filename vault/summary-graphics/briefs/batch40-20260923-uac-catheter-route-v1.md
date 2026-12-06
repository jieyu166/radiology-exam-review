---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-23
source_concept: uac-catheter-route
source_sha256: e35d519dc525470e939421ec8fddac16311ea01b47a9d717a280d44aa7c540b1
generation_method: builtin-imagegen
---

# UAC：動脈導管的路徑

![[summary-graphics/images/batch40-20260923-uac-catheter-route-v1.png]]

來源與考題：[[concepts/uac-catheter-route]]
圖片管理：[[summary-graphics/assets/asset-314a9005b58e2da6]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；僅涵蓋提示詞指定重點，未代表全文或醫師核准。本機版本尚未公開。

## 圖像讀回

UAC 臍動脈→內髂→總髂→主動脈次序正確；尖端另依影像規範確認。

## 來源紀錄

以下保留原概念筆記的參考資料，供回查。原有查證日期與全文閱讀聲明屬原筆記紀錄，本輪不將其視為重新查證完成。

[^1]: *Umbilical arterial catheters*. Radiopaedia.org（rID 12984，DOI [10.53347/rID-12984](https://doi.org/10.53347/rID-12984)；last revised 17 Mar 2026；經奇美 proxy 實際查證 accessed 2026-07-10）：導管應經 umbilicus → umbilical artery → internal iliac artery(前分支) → common iliac artery → aorta；tip 應置於主動脈，分高位線(T6-T10)與低位線(L3-L5)兩處。
[^2]: **Tier 1** Orscheln ES, Merrow AC Jr. *Umbilical Catheter Positions and Complications*. STATdx（Pediatrics, Dx, updated 10/27/21）Elsevier（經奇美 proxy 實際查證 accessed 2026-07-10）：UAC 正常路徑 umbilical artery → internal iliac artery → common iliac artery → aorta；tip 最佳位置為理想高位線降胸主動脈 T6-T10、可接受低位線遠端腹主動脈 L3-L4。錯位分類：Low(internal iliac artery 及分支)、High(主動脈弓/分支、經 ductus arteriosus 入肺動脈)、Wrong vessel(腹腔動脈、SMA、腎動脈、下肢)；首次置放 >50% 不正確；併發症含血栓、動脈瘤/假性動脈瘤與內臟/腎/肢體缺血。附圖說明 UAC 自臍部先下行入髂系統再上行至主動脈，可與 UVC 直接上行區分。

## 精確生成提示詞

```text
Use case scientific-educational. ONE landscape 16:9 Traditional Chinese medical teaching infographic. White background navy titles teal accents, large readable labels with ample spacing. Title「UAC：動脈導管的路徑」. Five LARGE connectednodes with downward then upward U shaped route ONLY labels「臍動脈」→「內髂動脈」→「總髂動脈」→「主動脈」. Genericcatheterline noinfantorrealisticanatomy. Bottom「路徑示意；尖端位置仍須依影像與臨床規範確認。」 No spinallevels.. STRICT: only specified claims. No invented anatomy, extra text, treatment algorithm or thresholds. All visuals labelled schematics, no simulated patient scans. Footer MUST exactly「教學示意圖｜待醫師覆核」visible with margin.
```

## 圖像修正提示詞

```text
本圖無額外編輯提示詞。
```
