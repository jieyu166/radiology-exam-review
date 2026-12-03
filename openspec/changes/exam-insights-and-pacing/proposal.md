## Why

模擬考結果頁目前只列答錯題號，考生看不出自己哪個次專科、哪個概念最弱，也無法直接把錯題拿去練；組卷的「概念 id」又要手打，實際上沒人記得 id。另一方面，每日新卡量是固定數字，考生不知道照目前速度能否在考前把題庫學完。這兩件事都是「考前衝刺」最需要的回饋與節奏控制。

## What Changes

- 模擬考結果頁加強：顯示總分；依次專科分組的正確率表（題數／答對／正確率，多次專科的題目每個次專科都計入）；依概念的正確率（只列題數 ≥2 的概念，正確率由低到高，最多 10 個，有 name 用 name、否則用 id）；答錯題（含未作答）清單可點開回顧題目與詳解；「錯題一鍵練習」以本次答錯＋未作答（含逾時）題目建立既有 drill 佇列。不計分題（unresolved／no_valid_answer 等）不列入任何分母。
- 模擬考設定頁的概念條件改為自動完成輸入：輸入名稱、別名或 id 片段即提示，可多選，以標籤（chip）顯示，資料來自 concepts index。
- 設定面板「複習排程」新增「考試日期」（可清空）與「依考試日期自動調整每日新卡」開關。開啟且日期有效時，每日新卡量 = ceil(今日開始時尚未學過的卡數 ÷ 距考試剩餘學習日數)，夾在 5–200；剩餘天數 ≤0 時停用自動並顯示「考試日期已過」。自動模式生效時手動「每日新卡上限」欄位改為唯讀並顯示被覆蓋的說明，手動值保留供關閉自動時使用。
- 今日複習頁與設定面板顯示「距考試 N 天，預計每日新卡 M 張」。
- 新設定 `examDate`、`autoNewPerDay` 納入 rex_progress settings 正規化與 LWW 同步；後端 `user_settings` 以新 migration 增加兩欄並接受／回傳這兩個欄位，舊資料預設關閉。

## Non-Goals

- 不做錯誤回報與概念名稱顯示（另一個變更負責；本變更對概念名稱只採「有 name 用 name、沒有退回 id」）。
- 不改 FSRS 演算法、佇列混排規則（每 4 張插 1 張新卡）或日界計算方式。
- 不做歷次模擬考的趨勢圖或跨場次彙整。
- 不部署 worker、不 push。

## Capabilities

### New Capabilities

- `exam-result-insights`: 模擬考結果頁的總分、次專科正確率、概念正確率、錯題回顧與錯題一鍵練習
- `exam-date-pacing`: 依考試日期自動計算每日新卡量、顯示倒數與預估、設定跨裝置同步

### Modified Capabilities

- `exam-builder`: 新增概念條件的自動完成多選輸入

## Impact

- Affected specs: exam-result-insights（新）、exam-date-pacing（新）、exam-builder（新增需求）
- Affected code:
  - New: js/scheduler/exam-insights.js, js/scheduler/exam-pacing.js, scripts/test_exam_insights.js, scripts/test_exam_pacing.js, worker/migrations/0005_settings_exam_date.sql
  - Modified: js/vault-app.js, js/review-view.js, js/data-loader.js, index.html, css/main.css, worker/src/fsrs-sync.js, worker/test/fsrs-sync.test.js, scripts/test_study_progress.js, .github/workflows/deploy-pages.yml, README.md
