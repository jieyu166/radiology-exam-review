# Concept 與 Summary 圖：醫師覆核後更新及發布

依 2026-09-24 abdominal-sarcoidosis v2 的實際流程整理。後續醫師審核其他概念與圖片時沿用。

## 1. 讀取更新與確認範圍

- `vault/concepts/<slug>.md` 是內容權威；讀取醫師最新修改，保留其醫學內容、引用、文獻分歧與考題。
- 找出現有 Summary 圖、`vault/summary-graphics/briefs/<既有名稱>.md`、對應 assets Markdown 與目前公開 URL。
- 檢查 Git 狀態，區分本次目標與其他尚未提交的筆記、圖稿。不要將其他批次一起發布。
- 「醫師已審核」才可標示已覆核；AI 圖像讀回、格式檢查不等於醫師核准。醫師覆核與對外發布是兩件事；有本次或既有明確發布授權才上傳及部署，已授權不重複詢問。

## 2. 更新圖稿與原 brief

- 使用 imagegen，先看舊圖，再依新內容修改；文字修正應精確，保留仍有效的例外與限制。
- 逐張讀回文字、解剖、箭頭、比例與版面；避免編輯某一句時遺失其他提醒。
- 圖片存成 `vault/summary-graphics/images/<既有名稱>-v2.png`（依目前版本遞增），保留舊圖。
- **更新原來的 brief 路徑**，讓既有 Obsidian 連結直接顯示新圖；更新圖中文字、來源 concept、source SHA256、生成／修正提示詞、讀回結果、考題 wikilink 與覆核狀態。修改前備份原 brief。
- 醫師明確確認後，圖中文字、concept 圖片 callout、brief 與 assets 標籤同步標示「醫師已覆核」（brief 可用 `status: physician-reviewed`）。這不代表整個 vault 都已覆核。
- 更新同一資產的版本紀錄及目前版本，保留歷史版本、公開 URL 與醫師備註。尚未上傳時使用本機圖稿引用；brief 可持續保留本機圖稿 embed。

## 3. 授權後一併上傳與更新引用

- 由 Codex 完成上傳時，**使用者不需要再透過圖片管理介面重複上傳**。管理頁是可選操作入口，不是發布必要步驟。
- 依 img-hosting skill 使用既有 CLI；優先使用專案 `Manager.upload()` 的快照、SHA256 去重及版本登錄機制。不可自行組帶憑證的 HTTP request，也不回顯金鑰或 deletehash。
- 上傳前核對 SHA256；同一 SHA 已有公開 URL 就沿用。逾時或結果不明先查紀錄，避免重傳。
- 上傳成功後同步資產 Markdown 的公開版本與 current，將目標 concept 的圖片 embed 及「開啟原尺寸圖片」更新為新 URL；只改明確確認的引用。
- 發布用 concept 不連到不發布的內部 brief；覆核追溯由本機 brief／管理紀錄保留。
- 下載公開圖片比對 SHA256，確認與已覆核本機版本一致。若預設程式 User-Agent 被拒絕，可用一般瀏覽器或 `curl -A 'Mozilla/5.0'` 驗證公開圖片，不繞過登入或安全挑戰。

## 4. 建置、部署與線上確認

- 核對 remote、分支、遠端狀態及精確待提交檔案；只 stage 本次已授權內容。JSON 是建置產物，不作醫師編輯來源。
- 工作區有其他變更時，用已提交來源的隔離副本加上本次筆記驗證，避免把未提交內容的測試誤當成此次部署的證據。
- 跑 `audit_vault_native_cutover.py`、`build_vault_site.py`、`validate_vault_site.py`、`build_static_site.py`；必要測試依 `.github/workflows/deploy-pages.yml`，讀取 exit code 與錯誤數。
- 推送 `main` 後追蹤對應 commit 的 GitHub Actions，確認 build、測試及 deploy 成功。
- 重新載入正式網站的 `#/concept/<slug>`，實際確認新版圖顯示、URL 正確、覆核標示正確；不能只以 Actions 成功宣稱圖片正常。
- 把公開 URL、commit、Actions 連結、驗證結果寫回 brief／發布紀錄。回覆線上文章連結，並明確告知無須重複上傳。

## 已完成案例

- concept：`vault/concepts/abdominal-sarcoidosis.md`
- 原 brief：`vault/summary-graphics/briefs/abd-abdominal-sarcoidosis.md`
- 資產：`asset-f823329530aedfcc`
- 圖片：`abd-abdominal-sarcoidosis-v2.png`
- [公開 v2](https://img-hosting.jieyu166.workers.dev/i/f0uggmc.png)
- 提交：`e3d7dccc009b5fa0bc252322736cb2390094a17a`
- [部署成功紀錄](https://github.com/jieyu166/radiology-exam-review/actions/runs/35954630612)
- 本機證據：`docs/reports/abdominal-sarcoidosis-v2-20260924/`

案例 ID、路徑及日期只供追溯；下次必須重新核對當下檔案及版本。
