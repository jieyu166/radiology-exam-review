# MSK Summary 圖最終稽核

2026-09-08。原始 176 篇 MSK concepts 均有完整處置，沒有待製作項目。

| 處置 | 篇數 |
|---|---:|
| 新製圖稿 | 115 |
| 共用圖稿 | 9 |
| 範圍複雜／來源疑義暫緩 | 52 |
| 合計 | 176 |

共選定 119 張不同圖片，涵蓋 124 篇概念；115 張本輪新圖、4 張沿用既有 NR／ABD 圖。共用同一新圖的概念分別保留自己的 brief。所有稿件維持 `publish:false`，內容與 AI 解剖示意均待醫師覆核。

## 交付

- Obsidian 入口：`vault/醫師覆核-MSK Summary圖-2026-09-08.md`。
- 圖庫、文案索引、176 篇覆蓋清單及優先疑義：`vault/summary-graphics/MSK*.md`。
- 每篇 brief 含原 concept、來源／存取層級、相關考題 wikilinks、選定圖片與讀回備註。
- 圖片管理新增 115 份 MSK 本機資產。保留舊版本，沒有覆寫既有資產 metadata，沒有上傳 Cloudflare。

## 實跑結果

`integrate_msk.py` exit **0**：176 篇、115 新資產、0 舊資產修改、0 上傳。

`validate_msk.py` 的 MSK 結構檢查 **0 errors**：181 份 Markdown、1,759 個 wikilinks、283 條預期考題連結、119 張選圖及169 個資產本機版本均檢查完成；176 篇原 concepts 的 SHA-256 全部不變，全部處置完整。

完整保留檢查仍回 exit **1**，最後檢查時開始前856份既有檔案中有 **6 份同期差異**，不是 MSK 結構錯誤：ABD acute-hepatitis-us 的 v1／v2、acute-pyelonephritis v1 與三份 ABD brief。使用者明確確認 hepatitis v1 為醫師修改；其餘差異未擅自還原或推定核准。完整路徑及說明見 `validation.json`、`concurrent-physician-edits.md`。醫師仍在覆核，這是當次檢查快照；保留原 baseline，未用重設 baseline 隱藏差異。

`check_manager_readonly.py` exit **0**：119 張選圖全在 HTTP 目錄，MSK 標籤資產115筆；抽樣9張圖片回HTTP200、PNG型別且位元組與本機一致。只讀，沒有上傳／儲存／換圖操作。

主端另在實際瀏覽器確認管理介面重新載入後343筆資產，搜尋MSK顯示115筆；月骨周損傷選中v3，畫面確實顯示該PNG。引用反查顯示兩份筆記：MSK圖庫與該圖brief；介面明示未修改筆記。此為瀏覽器讀取驗證，沒有測試修改或上傳。

各批逐圖QA與主端獨立抽查見 `batch-1-qa.md`、`batch-2-qa.md`、`batch-3-qa.md`、`batch-4-qa.md`、`main-readback.md`。圖面讀回與來源摘要查核不能取代醫師審核。

## 網站未顯示圖片的原因及限制

主端實查線上仍為舊App，ALD concept的圖片數為0；本機新Markdown架構尚未部署。新圖在覆核brief，原concept尚未嵌入Summary圖，生成或換本機PNG不會自動上線。

本次順帶修正新架構的相對圖片路徑與並行索引fallback兩個問題。主端重新執行4項JS測試，各exit0。正式內容建置唯讀檢查仍 **failed／exit1**：34個question_options、6個missing_required_asset，共40個既有硬錯誤。未繞過檢查、未建置／部署網站。詳見 `site-image-publication-audit.md` 與 `site-build-readonly-validation.json`。

醫師選定版本後，須上傳Cloudflare、把正式URL嵌入對應concept，完成發布資料修正與建置驗證後再部署。
