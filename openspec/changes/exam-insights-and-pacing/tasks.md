## 1. 純函式模組

- [x] 1.1 新增 `RexScheduler.examInsights.summarizeExam`（js/scheduler/exam-insights.js），實作 Exam result summary with per-subspecialty accuracy 與 Weakest concepts in the exam 的計算：依「結果彙整放在新模組 `RexScheduler.examInsights`」、「次專科與概念的來源：questions index entry」、「未作答（含逾時）算錯題、進入錯題練習」決策，回傳 score／bySubspecialty（多次專科每科計入、未分類、正確率升冪排序）／byConcept（題數 ≥2、最多 10、名稱退回 id）／missed（答錯＋未作答，考卷順序）；驗證：`node scripts/test_exam_insights.js` 的 0 題、全對、全錯、多次專科、不計分題、逾時、概念門檻與上限、名稱退回案例通過。
- [x] 1.2 在同模組新增 `suggestConcepts`，依「概念自動完成：純函式排序 + 輕量 chip UI」決策比對 id／name／aliases、前綴優先再依名稱、排除已選、上限 8、空查詢回空陣列；驗證：`node scripts/test_exam_insights.js` 的 ranking（ab → ABPA、Brain abscess、Lung abscess）、別名命中、排除已選案例通過。
- [x] 1.3 新增 `RexScheduler.examPacing`（js/scheduler/exam-pacing.js）：`normalizeExamDate`、`daysUntil`、`computePacing`、`label`，實作 Automatic daily new-card computation，依「每日新卡計算放在 `RexScheduler.examPacing`」與「未學數的口徑」決策（dayKey 來自 due-window、unlearned + introducedToday、unlearned 0 → 0、≤0 天 expired）；驗證：`node scripts/test_exam_pacing.js` 的正常、考試前一天、考試當天、已過期、未設日期、開關關閉、下限 5、上限 200、unlearned 0、台北 03:59 日界、非法日期案例通過。

## 2. 設定資料與同步

- [x] 2.1 data-loader 的 `DEFAULT_SETTINGS`／`_normalizeSettings` 加入 `examDate`、`autoNewPerDay`（Exam date and automatic daily new-card setting），`mergeSnapshot` 合併 settings 時缺欄保留本機值（依「同步：欄位白名單 + 缺欄保留」決策）；驗證：`node scripts/test_study_progress.js` 新增的預設值、非法日期、setSettings 正規化、snapshot 缺欄保留斷言通過。
- [x] 2.2 worker 新增 migration 0005（user_settings 加 exam_date、auto_new_per_day），`validateSettings` 缺欄回 null、`uploadSettings` 以 COALESCE 保留既有值、`fsrsSnapshot` 回傳兩欄，實作 Exam-date settings sync across devices；驗證：`cd worker && npm test` 中 round trip 與舊客戶端缺欄保留測試通過，既有 settings 測試仍通過。

## 3. 前端介面

- [x] 3.1 vault-app 結果頁（`_finishExam`）改用 `summarizeExam` 輸出總分、次專科表、概念表、錯題回顧（`<details>` 展開時以 `VaultQuestionView.renderHtml` 靜態揭曉，依「錯題回顧用靜態 renderHtml、按需展開」）與「錯題一鍵練習」（依「錯題一鍵練習重用 `_startDrill`」），實作 Review missed questions and drill them；驗證：瀏覽器完成 5 題模擬考後結果頁顯示各區塊，按「錯題一鍵練習」進入 drill 橫幅且題數等於錯題＋未作答數。
- [x] 3.2 vault-app 模擬考設定頁把概念 id 文字欄換成自動完成 chip 輸入，實作 Concept filter autocomplete（方向鍵、Enter、Escape、Backspace、點選、移除 chip，選取結果寫入 `examUi.filters.concepts` 並刷新題池數）；驗證：瀏覽器輸入名稱片段出現建議、可多選、題池數隨之變化。
- [x] 3.3 設定面板「複習排程」新增考試日期 date input（可清空）、自動開關與 5–200 說明，vault-app `_bindSchedulerSettings` 綁定並在自動模式 active 時把手動欄位設為 readonly 並顯示說明（依「自動模式與手動設定的關係：覆蓋、手動欄位唯讀」），實作 Pacing display and manual setting override；驗證：瀏覽器設定未來日期並開啟自動後面板顯示「距考試 N 天，預計每日新卡 M 張」且手動欄位唯讀，設過去日期顯示「考試日期已過」且手動欄位可編輯。
- [x] 3.4 `ReviewView.mount` 支援 `deps.newPerDayOverride`，vault-app `_renderReview` 計算 pacing、傳入 override 並在頁面顯示倒數與預估；驗證：`node scripts/test_review_view.js` 新增 override 斷言通過，瀏覽器今日複習頁顯示預估且計數列每日新卡上限等於 M。
- [x] 3.5 `css/main.css` 檔尾以註解標示的區塊新增結果頁表格、錯題回顧、chip 自動完成、pacing 提示樣式；`index.html` 新增兩個 script 並把改過的 js／css 的 `?v=` 改為 `exam-insights-20261204`；驗證：瀏覽器載入無 console error，新樣式生效。

## 4. CI、文件與整體驗證

- [x] 4.1 `.github/workflows/deploy-pages.yml` smoke tests 加入 `node scripts/test_exam_insights.js` 與 `node scripts/test_exam_pacing.js`；README「學習排程與統計」段補結果頁與考試日期說明（含 worker 先 migrate 再 deploy）；驗證：`python scripts/test_deploy_workflow.py` 通過且 workflow 含兩個新指令。
- [x] 4.2 全量驗證：deploy-pages.yml 列出的所有 node／python 測試、`cd worker && npm test`、`python scripts/audit_vault_native_cutover.py --vault vault --report tmp/a.json`、`python scripts/build_vault_site.py --vault vault --output dist --report dist/build-report.json`、`python scripts/validate_vault_site.py --vault vault --output dist --report tmp/v.json`、`python scripts/build_static_site.py --output dist` 全部回傳 0。
