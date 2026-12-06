---
publish: false
subspecialty: [CV, PED]
source_concept: holt-oram-syndrome
source_concepts: [holt-oram-syndrome]
source_sha256: 3ab361b7aaf48b54389e549f3a9be2471fa7f014e73eb85cbabedcb36f4b6a17
date: 2026-10-18
status: image-generated-needs-physician-review
generation_method: builtin-imagegen
---

# Holt-Oram syndrome｜心手症候群

![[summary-graphics/images/cv-ped-holt-oram-syndrome-v2.png]]

> [!warning] 待醫師覆核
> 手部改用使用者提供的 X 光影像，左側正常、右側 radial ray 異常；心腔仍為 AI 教學示意。此影像不代表已確認個案的 Holt-Oram 診斷。2026-10-18 經醫師授權已上傳並發布，仍待醫師覆核。圖片 from Radiopaedia.

來源概念：[[concepts/holt-oram-syndrome]]

圖片管理：[[summary-graphics/assets/asset-18ffe9645a0b69c2]]

相關考題：[[questions/2019/2019-040|2019-040]]、[[questions/2022/2022-502|2022-502]]

## Summary 圖重點

- TBX5、體染色體顯性遺傳；橈側列／拇指異常與心臟異常相連。[^1][^2]
- 手部依使用者指定更換為 X 光比較：左側正常、右側 radial ray 異常；文字列出疾病的不同表現，不表示全部出現在這張影像。[^1]
- ASD、VSD 分成兩張心腔簡圖；ASD 畫在心房中膈，VSD 畫在心室中膈。傳導異常另列，不與結構缺損混為一談。[^1]
- 橈側列異常時提醒評估心臟；胎兒心超來自原概念的 STATdx 引用，本輪未重新登入該來源。
- 下肢、腎臟或顱面異常提示考慮其他診斷，不寫成絕對排除。[^1]

## 醫師覆核重點

- 覆核貼入影像是否忠實保留原始骨骼、方向與軟組織輪廓。原始提供檔另存於本輪報告資料夾，便於逐一比對。
- 左／右是圖片中的位置，不推定兩張手部影像來自同一患者；不推定影像個案已確診 Holt-Oram。
- Secundum ASD 應在心房中膈中段；VSD 示例位於肌肉部心室中膈。請確認標線及 RA／LA／RV／LV 對應。
- 原文 2019 年 coarctation 答案有爭議、2022 年 pulmonary atresia 為考題答案；本圖不將這些考題選項列為絕對排除條件。
- 省略來源不同的盛行率、心臟異常比例及新發突變比例，避免圖像過度擁擠。

## 來源與本輪查核範圍

以 2026-10-17 更新的 concept 為內容來源。2026-10-18 另查 GeneReviews 與原始病例系列的公開摘要／搜尋可讀內容，核對 radial ray、ASD／VSD、傳導異常、TBX5 與非典型器官受累。原 concept 所載「全文已讀」為既有紀錄，不代表本輪重新閱讀所有全文。

[^1]: Vanlerberghe C, Petit F. Holt-Oram Syndrome. GeneReviews. [NBK1111](https://www.ncbi.nlm.nih.gov/books/NBK1111/). 原 concept 記載更新日期 2025-07-31。
[^2]: Vanlerberghe C, et al. Holt-Oram syndrome: clinical and molecular description of 78 patients with TBX5 variants. Eur J Hum Genet. 2019;27:360–368. doi:10.1038/s41431-018-0303-3. [PubMed](https://pubmed.ncbi.nlm.nih.gov/30552424/).

## 產製紀錄

- 內建 imagegen；提示詞：`docs/reports/holt-oram-summary-20261018/prompts.md`。
- SHA256：`c3ad79ebe6aa44005f01db12570f8e02cae87538e2ab55e0e9eeb94b3602ccb9`。
- 檢查圖片可解碼、概念圖像連結、圖稿及資產 current；AI 檢查不等於醫師核准。


## v2：替換手部影像（2026-10-18）

- 使用者提供 X 光並指定「左邊正常、右邊 radial ray」；移除原手部插畫與 Radius／Ulna／Thumb 標線。
- 手部圖片標示「使用者提供」，未推定來自任何網站。來源作者／原始出處尚未提供。
- 保留心臟示意及其他文字，頁尾改為區別提供影像與心臟示意。新版待醫師覆核，尚未上傳。
- 由內建 imagegen 合成；不宣稱影像像素與原始檔完全一致。原始檔保留於 `docs/reports/holt-oram-summary-20261018/v2/user-provided-hand-original.png`。
- 完整編輯提示詞：`docs/reports/holt-oram-summary-20261018/v2/prompt.md`。

## 公開版本紀錄（2026-10-18）

- 經醫師授權，以專案 `Manager.upload()` 上傳 v2：[公開 v2](https://img-hosting.jieyu166.workers.dev/i/XuNoMHk.png)（版本 XuNoMHk，資產 [[summary-graphics/assets/asset-18ffe9645a0b69c2]]）。
- 下載公開圖 SHA256 `c3ad79ebe6aa44005f01db12570f8e02cae87538e2ab55e0e9eeb94b3602ccb9`，與本機 v2 相符。
- concept 圖片 callout 改為公開 URL，移除對本 brief 的連結；標示維持「待醫師覆核」。
- 發布狀態：status 維持 `image-generated-needs-physician-review`；上傳發布不等於醫師覆核。
- 部署：commit `10287418`（concept），推送至 `83c0b925`；[Actions run 39049637914](https://github.com/jieyu166/radiology-exam-review/actions/runs/39049637914) build／deploy 成功；線上 `#/concept/holt-oram-syndrome` 顯示 XuNoMHk.png，標示「待醫師覆核」。醫師已確認手部 X 光可公開。
