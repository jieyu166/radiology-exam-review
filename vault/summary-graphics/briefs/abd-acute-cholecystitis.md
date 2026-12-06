---
publish: false
subspecialty:
  - ABD
source_concept: acute-cholecystitis
source_sha256: 6e9957ad3e754117cddfc5f8049f6f5695b4f283104265765fe0d600933b1d19
status: physician-reviewed
---

# 急性膽囊炎｜結石性 vs 無結石性

![[summary-graphics/images/abd-acute-cholecystitis-v2.png]]

> [!info] 圖片醫師已覆核（2026-09-24）
> AI 生成示意圖；非真實病例影像。

來源概念：[[concepts/acute-cholecystitis]]

## 範圍與判定

與 [[concepts/acute-cholecystitis]] 合併兩類比較；只畫辨識線索，非診斷或處置流程。

## 圖中文字

- Calculous：膽囊結石合併發炎徵象[^1]
- Acalculous：無結石，常見於重症背景[^1]
- 共同線索：膽囊擴張、壁增厚、周圍液體[^1]
- 壁增厚非專一；須結合臨床[^1]

## 來源查核

[^1]: [Accuracy of ultrasonography in the diagnosis of acute calculous cholecystitis: review of the literature](https://pmc.ncbi.nlm.nih.gov/articles/PMC3711721/)；[What imaging modalities should be considered in suspected acute acalculous cholecystitis?](https://pmc.ncbi.nlm.nih.gov/articles/PMC12630445/)；[Recent advances in management of acalculous cholecystitis](https://pmc.ncbi.nlm.nih.gov/articles/PMC6194724/)。；本輪存取：公開索引擷取之文章段落，非全文逐頁讀取（2026-09-07）。

保留影像徵象的非專一性；未新增處置建議。

本輪未宣稱 STATdx、Radiopaedia、ClinicalKey、RadioGraphics、AJR 五來源全文皆已閱讀。

## 醫師覆核題目

- [[questions/2021/2021-300]]
- [[questions/2022/2022-469]]

## 圖像讀回 QA

左右膽囊有／無結石清楚，重症背景與共有3徵象、壁增厚非專一均讀回正確。沒有處置指示。

## 2026-09-24 v2 覆核標示與發布

醫師已確認圖片並授權上傳部署。使用內建 imagegen，提示詞：僅將最下方「示意圖・待醫師覆核」改為「示意圖・醫師已覆核」，其餘文字、插圖與版面保留。已逐張讀回，醫學重點與限制保留。上方 source_sha256 保留原製圖快照。

目前 concept SHA256：`b09b948831a887b645a5025d16c1e1f585c301411dc5700a60d22d75c3f333cc`。

[Cloudflare v2](https://img-hosting.jieyu166.workers.dev/i/tvvkYof.png)；圖片 SHA256：`be89c1e160331b247dca078f1cbc459b6d2de616d0d2f92fddb6e98088564da1`。部署結果見 docs/reports/reviewed-two-20260924。

部署完成：commit 0c458f9bbf740eefea846118ea51f0027d017f97；[GitHub Actions 成功](https://github.com/jieyu166/radiology-exam-review/actions/runs/35979953561)。正式網站已目視確認新版圖片與「醫師已覆核」頁尾。
