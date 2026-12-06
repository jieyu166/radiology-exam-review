# 圖片與筆記管理

醫師更新 concept 並審核圖片後，依 [Concept 與 Summary 圖覆核發布流程](concept-summary-review-publication.md) 更新原 brief、圖片版本、Cloudflare 引用與網站。由 Codex 一併上傳時，不需在本介面重複上傳。

本機管理介面支援修改圖片標題與標籤、上傳新版本並保留舊版，以及反查概念／題目／圖稿的圖片引用。標題、標籤、版本資料以 `vault/summary-graphics/assets/*.md` 為權威，可在 Obsidian 直接編輯；Cloudflare 僅儲存公開圖片。管理器不會把標題／標籤同步到圖床。

## 啟動

Windows 建議直接雙擊專案根目錄的 `start-image-manager.cmd`。它會啟動隱藏背景服務並開啟瀏覽器；服務已運行時直接沿用，不會重複啟動。重新開機後需再次執行。只開啟管理頁網址不會啟動 Python 服務。

若顯示「Failed to fetch」或無法連線，先執行此啟動檔，再重新整理頁面。若中斷前正在上傳，先匯入歷史核對結果，避免重傳。背景服務日誌與 PID 位於 `tmp/image-asset-manager/`。

需求：Python 3.10 以上（標準函式庫即可）、Git Bash，以及已設定完成的 `img-hosting` CLI。此機使用 `C:/Program Files/Git/bin/bash.exe` 與 `C:/Users/jai16/Downloads/img-hosting/img-hosting/bin/img-hosting`。憑證由 CLI 自行讀取，管理器不讀取或顯示金鑰、deletehash。

於專案根目錄執行：

```powershell
python -B scripts/image_asset_manager.py --port 8765
```

若 Windows 的 `python` 指向商店捷徑，此機可用：

```powershell
& 'C:/Users/jai16/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -B scripts/image_asset_manager.py --port 8765
```

瀏覽器開啟 `http://127.0.0.1:8765`；不要改用 `localhost`。服務只綁定 loopback，不可當公開網站部署。以 Ctrl+C 停止。

## 操作

1. 按「掃描本機筆記與選用圖稿」：辨識筆記中的既有圖床 URL 與 brief 引用的本機圖片，建立缺少的資產 Markdown。此步不會上傳。
2. 按「從圖床匯入歷史清單」：透過 CLI 讀完所有分頁再匯入；已有紀錄的標題與標籤保留。歷史圖的原始 SHA 未知，不宣稱能辨識重複二進位檔。
3. 選取資產，修改標題／標籤後儲存。若 Obsidian 已修改同檔，網頁會拒絕覆寫，請重新載入。
4. 要換新圖，先把 PNG/JPEG/GIF/WebP 放在 `vault/summary-graphics/images/`，按重新載入後在該資產選取圖稿，再按上傳。上傳會產生新 URL；舊版與原筆記引用都保留。檔案上限 30 MB。
5. 按「查詢筆記引用」，查看各版本引用的筆記路徑。反查範圍是本 vault 的 Markdown，排除資產 metadata、隱藏資料夾與 references。
6. 選擇來源與公開目的版本，按「預覽受影響筆記」。比較新舊圖片、展開逐行 Markdown 差異，勾選檔案，再按套用。套用前會重新比對資產與筆記 SHA256，建立逐檔備份；內容已變動就停止。
7. 套用後保留畫面上的換圖紀錄 ID；需要回復時輸入此 ID。原始位元組與 manifest 保存在 `tmp/image-asset-manager/backups/<ID>/`，不進 Git。回復逐檔寫入前再次比對 SHA；若筆記已再次修改，需人工比較備份。部分回復後遇到衝突或寫入失敗，會顯示完成數並保留 `restore-progress.json`；處理問題後可用同一 ID 重試，已回復且內容未變的檔案會略過。

可以修改圖片檔本身並上傳為新版；此介面不直接重繪圖中文字。AI 產圖仍需透過 imagegen，醫學內容仍須醫師覆核。

## 引用與限制

- 可辨識標準 Markdown 圖片及 HTML `img` 的引號包覆 `src` 中的本圖床 URL，以及 `![[summary-graphics/images/檔名.png]]` 格式的完整 Obsidian 圖片嵌入。圖片 URL 的 query／fragment 會在換圖時保留。排除程式碼圍欄、行內／縮排程式碼、HTML 註解、裸 URL 與一般連結；不把裸 wikilink 改成圖片。其他相對路徑、僅檔名嵌入及 reference-style Markdown image 尚不支援。
- 本機圖片發布會將上述 embed 換成標準 Markdown 圖片 URL；原 alias 會保留為 alt 文字（寬度 alias 不會轉成網站寬度設定）。
- 資產 metadata 具有固定標題、欄位與版本表；醫師自由補充請放在「醫師備註」之後。不要手動改動版本 ID、URL、SHA 欄位，亦不要在固定結構間插入需保留的自訂區塊。
- 同一份圖稿如果分別出現本機路徑與尚未登錄 SHA 的舊 URL，可能形成兩筆資產。管理器不猜測兩者相同，也不提供遠端刪除。
- 已記錄 SHA 的公開版本會阻止重複上傳；上傳中使用固定快照，避免原檔更新使 SHA 與雲端內容不一致。若上傳成功但 metadata 同時被修改，公開 URL 與快照 SHA 另存資產，重新載入後處理；此補救不依賴原圖仍存在，本機路徑僅保留為參照。
- 圖床網路中斷或逾時可能發生「遠端已收件、本機未收到結果」；請先匯入歷史清單核對，勿立即重傳。未提供跨程序資料庫交易或多個管理服務同時寫入保證。
- 前端只接受同來源操作並使用 CSRF token。這不取代本機 OS 權限；可信任的本機程式仍能呼叫服務。

## 測試

```powershell
python -B -m unittest discover -s scripts -p test_image_asset_manager.py -v
node scripts/test_image_asset_manager.js
```

測試使用暫存 vault 與假的 CLI，涵蓋 metadata 衝突、CRLF 醫師備註保留、上傳快照與去重、引用預覽／勾選／備份／回復、CLI 機密欄位過濾、真實本機 HTTP 的 Host／Origin／CSRF／路徑與錯誤狀態，以及前端操作互鎖。測試不會真的上傳或刪除圖片；遠端可用性與真實瀏覽器操作另行驗證。
