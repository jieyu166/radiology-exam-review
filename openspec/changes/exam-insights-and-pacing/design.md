## Context

前端是純 JS 單頁應用：`VaultApp`（js/vault-app.js）負責路由與模擬考設定／作答／結果頁，模擬考狀態機在 `ExamSession`（js/exam-session.js），組卷與排程純函式在 `window.RexScheduler.*`（js/scheduler/）。結果頁目前只用 `VaultQuestionView.scoreAnswers` 算總分並列出答錯題號。今日複習（`ReviewView.buildQueue`）以 `settings.newPerDay` 決定當日新卡上限，日界由 `RexScheduler.dueWindow.dayWindow`（UTC+8、預設 04:00）決定。設定存在 rex_progress v3 的 `settings`，經 outbox 以整包 LWW（`updatedAt`）同步到 worker 的 `user_settings` 表（欄位白名單寫死在 `validateSettings` 與 SQL）。

限制：另一個 helper 同時在改題卡檢視（vault-question-view.js）、worker 回報 API 與 compiler concepts index，因此本變更不動那些檔，概念名稱只採「有 name 用 name、否則 id」；vault-app.js 只在既有函式內局部修改，不重排結構。

## Goals / Non-Goals

**Goals:**

- 結果頁的彙整計算（總分、次專科、概念、錯題清單）全部放在可 node 測試的純函式模組。
- 每日新卡自動計算放在純函式模組，重用 due-window 的 dayKey。
- 新設定欄位在前端正規化、outbox、snapshot 合併與後端白名單／資料表全鏈路一致，且對舊客戶端、舊後端都向下相容。

**Non-Goals:**

- 錯誤回報、概念名稱顯示改版、compiler concepts index 欄位調整。
- 改 FSRS、佇列混排比例或日界規則。
- 歷次模擬考趨勢、跨場次彙整。
- 部署 worker 或前端。

## Decisions

### 結果彙整放在新模組 `RexScheduler.examInsights`

新增 js/scheduler/exam-insights.js，匯出 `summarizeExam(input)` 與 `suggestConcepts(concepts, query, options)`。`summarizeExam` 吃已解析好的題目清單（id、subspecialties、conceptIds、scorable、chosen、correct），不直接依賴 DOM 或 VaultQuestionView，由 vault-app 在結果頁把 record／index entry 轉成這個形狀。替代方案是擴充 `VaultQuestionView.scoreAnswers`，但該檔正由另一個 helper 修改，且它不知道 index 的次專科與概念，因此不採用。

### 次專科與概念的來源：questions index entry

次專科用 index entry 的 `subspecialty`（清單或舊版字串，與 `_subs` 相同正規化），概念用 entry 的 `conceptIds`。record 不一定帶這兩欄，index 是組卷時已用的同一份資料，口徑一致。沒有次專科的計分題歸到「未分類」。

### 未作答（含逾時）算錯題、進入錯題練習

總分沿用 `scoreAnswers` 口徑：未作答計入分母不計入答對。「錯題」清單與「錯題一鍵練習」= 計分題中答錯＋未作答（含逾時），依考卷順序。理由：使用者要求「含超時未答」，而提早交卷留下的空白題同樣是沒掌握的題。不計分題一律不列入任何分母、也不進錯題清單。

### 錯題回顧用靜態 renderHtml、按需展開

每題一個 `<details>`，展開時才以 `VaultQuestionView.renderHtml(note, { selected: chosen, revealed: true }, { mode: 'card' })` 產生揭曉狀態的 HTML（note 在交卷時已全部載入，不再發請求），並附「在卡片模式開啟」連結。不呼叫 `bind`，避免回顧時誤點選項又寫入作答紀錄。

### 錯題一鍵練習重用 `_startDrill`

直接呼叫既有 `_startDrill(ids, '錯題練習：模擬考 …')`，佇列順序 = 考卷順序，不做跨年交錯洗牌（題數少且使用者剛做過，保留順序方便對照）。

### 概念自動完成：純函式排序 + 輕量 chip UI

`suggestConcepts` 以小寫子字串比對 id、name、aliases；排序鍵：前綴命中（id 或 name 以查詢開頭）優先，其次依顯示名稱（`localeCompare`），最多 8 筆，排除已選。UI 是 chip 列＋文字輸入＋`role="listbox"` 下拉，支援方向鍵、Enter、Escape、空白時 Backspace 刪最後一個 chip。選取的 id 存在 `examUi.filters.concepts`，`_readExamForm` 改從這個陣列讀，不再解析文字。輸入空字串不顯示建議（避免 2000+ 概念一次列出）。

### 每日新卡計算放在 `RexScheduler.examPacing`

新增 js/scheduler/exam-pacing.js，匯出：

- `normalizeExamDate(value)`：合法 `YYYY-MM-DD`（含真實日期檢查，2026-02-30 不合法）回傳原字串，否則 `''`。
- `daysUntil(examDate, dayKey)`：以 `Date.UTC` 計算兩個日曆日的差（exam − today），不含考試當天。
- `computePacing({ settings, now, unlearned, introducedToday })` → `{ status, daysLeft, perDay, effectiveNewPerDay, min, max }`，`status` 為 `off`（開關關）、`no-date`（未設日期）、`expired`（剩餘 ≤0）、`active`。
- 常數 `MIN_NEW_PER_DAY = 5`、`MAX_NEW_PER_DAY = 200`。

剩餘天數以 `dueWindow.dayWindow(now, { dayStartHour }).dayKey` 為「今天」，所以台北 04:00 前仍算前一天；考試當天剩 0 天（當天不再排新卡），視為 `expired` 並顯示「考試日期已過」。`unlearned` 用「今日開始時」的未學數 = 目前未學數 + 今日已引入新卡數，使當天數字不會因為邊做邊變小；`unlearned` 為 0 時 perDay = 0（不套下限）。

### 自動模式與手動設定的關係：覆蓋、手動欄位唯讀

自動模式 `active` 時，`effectiveNewPerDay = perDay` 覆蓋手動 `newPerDay`，手動欄位設為 `readonly` 並顯示「自動模式中，手動值 X 暫不使用」；手動值仍保存在 settings，關閉開關或考試日期已過時恢復使用。替代方案是把計算結果寫回 `newPerDay`，但那會把衍生值同步到其他裝置、覆蓋使用者手動值，而且每天要寫一次 settings，因此不採用。佇列端：`ReviewView.mount` 新增可選 `deps.newPerDayOverride`，有值時以 `Object.assign({}, settings, { newPerDay })` 傳給 `buildQueue`，`buildQueue` 本身不變。

### 未學數的口徑

全題庫中計分題（index entry `scorable !== false`）且沒有 FSRS card 或 card `state === 0` 的題數，不受篩選列影響（考前要學完的是整個題庫）。

### 同步：欄位白名單 + 缺欄保留

前端 `DEFAULT_SETTINGS` 新增 `examDate: ''`、`autoNewPerDay: false`，`_normalizeSettings` 正規化；`mergeSnapshot` 中若下載的 settings 缺這兩欄，保留本機值（舊後端尚未 migrate 時不會把本機考試日期清掉）。後端新增 migration 0005 以 `ALTER TABLE user_settings ADD COLUMN exam_date TEXT NOT NULL DEFAULT ''` 與 `auto_new_per_day INTEGER NOT NULL DEFAULT 0`；`validateSettings` 對缺欄回傳 `null`，upsert 用 `COALESCE(?, user_settings.exam_date)` 保留既有值（舊版快取客戶端上傳不會清掉考試日期）；snapshot 回傳 `examDate`、`autoNewPerDay`（布林）。

## Implementation Contract

**行為**

- 交卷後結果頁依序顯示：總分（`答對 / 計分題數（%）`）、答錯／未作答／逾時摘要、「錯題一鍵練習」按鈕（有錯題時）、次專科正確率表、概念正確率表（有符合條件的概念時）、錯題回顧清單、既有的「再考一次」與 seed。
- 模擬考設定頁的概念欄位為自動完成多選。
- 設定面板「複習排程」多出考試日期、自動開關與說明文字；今日複習頁在計數列上方顯示倒數與預估。

**介面**

- `RexScheduler.examInsights.summarizeExam({ items, conceptNames, minConceptQuestions = 2, maxConcepts = 10 })`，`items[i] = { id, subspecialties: string[], conceptIds: string[], scorable: boolean, chosen: string|string[]|null, correct: boolean, expired: boolean }`；回傳 `{ score: { total, correct, wrong, skipped, unscored, pct }, bySubspecialty: [{ key, label, total, correct, pct }], byConcept: [{ id, name, total, correct, pct }], missed: [{ id, chosen, expired, kind: 'wrong'|'skipped' }] }`。
- `RexScheduler.examInsights.suggestConcepts(concepts, query, { exclude = [], limit = 8 })` → `[{ id, name, matched }]`。
- `RexScheduler.examPacing.computePacing({ settings, now, unlearned, introducedToday })` → `{ status: 'off'|'no-date'|'expired'|'active', daysLeft: number|null, perDay: number|null, effectiveNewPerDay: number, min: 5, max: 200 }`；`RexScheduler.examPacing.label(pacing)` 回傳顯示文字（`距考試 N 天，預計每日新卡 M 張`、`考試日期已過` 或 `''`）。
- rex_progress settings：`{ newPerDay, dayStartHour, examSecondsPerQuestion, examDate: string, autoNewPerDay: boolean, updatedAt }`。
- `/sync/settings` 接受同形狀；`/sync/snapshot` 的 `settings` 多回傳 `examDate`、`autoNewPerDay`。

**失敗模式**

- 不合法日期正規化為 `''`（前後端皆然），不報錯。
- `RexScheduler.examPacing` 未載入時，複習頁與設定面板不顯示預估並使用手動值。
- 結果頁某題 note 載入失敗時沿用既有行為（該題不計入 records），錯題回顧以題號顯示且只提供卡片模式連結。

**驗收**

- `node scripts/test_exam_insights.js`、`node scripts/test_exam_pacing.js` 覆蓋 0 題、全對、全錯、多次專科、不計分題、逾時、概念門檻與上限、名稱退回、自動完成排序；考試當天、已過期、未設日期、開關關閉、上下限、unlearned 為 0、04:00 日界。
- `node scripts/test_study_progress.js` 覆蓋新欄位預設、正規化、snapshot 缺欄保留。
- `cd worker && npm test` 覆蓋 round trip 與缺欄保留。
- 瀏覽器實測：5 題模擬考 → 結果頁各區塊 → 錯題一鍵練習 → 概念自動完成 → 考試日期設定 → 今日複習顯示。

**範圍**

- 範圍內：上述兩個新模組、vault-app 的結果頁／設定頁／複習頁／設定面板綁定、review-view 的 override 參數、data-loader settings、worker settings 與 migration、index.html、css 檔尾區塊、測試、deploy-pages 測試清單、README。
- 範圍外：vault-question-view.js、compiler、concept-filter.js、worker 回報 API、`vault/` 內容、`docs/reports/`。

## Risks / Trade-offs

- [後端先部署程式、後 migrate 會讓 settings upsert 因缺欄失敗] → 部署順序固定為先 `npm run migrate:remote` 再 `npm run deploy`，寫在回報與 README。
- [舊版快取前端上傳不含新欄位的 settings] → 後端 COALESCE 保留既有值；前端合併缺欄時保留本機值。
- [整包 LWW：兩台裝置先後改不同欄位，後者覆蓋前者] → 沿用既有語意，不在本變更處理欄位級合併。
- [考試當天顯示「考試日期已過」字面略不精確] → 依需求規格「剩餘天數 ≤0 時停用自動」實作，設定面板說明補「考試當天起停用」。
- [概念索引 2000+ 筆，每次輸入都線性掃描] → 只在輸入 ≥1 字時計算、上限 8 筆，成本可忽略。
