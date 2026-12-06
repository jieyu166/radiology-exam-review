# 圖片管理介面驗證（2026-09-06）

本機 Python＋HTML 介面已實作標題／標籤編輯、保留舊版的新版本上傳，以及 Markdown 圖片引用預覽、選擇套用與備份還原。資產 Markdown 是權威檔案；Cloudflare 儲存圖片。

## 已驗證

- 重新執行 `python -B -m unittest discover -s scripts -p test_image_asset_manager.py -v`：20 tests，OK，exit 0。
- `node scripts/test_image_asset_manager.js`：10 assertions passed，exit 0。
- 使用 img-hosting CLI 實際唯讀取得歷史清單 5 筆並匯入；未輸出 API key 或 deletehash。
- 實際瀏覽器操作本機 vault：搜尋 CCM、修改標題與標籤並儲存、查得 4 份引用 Markdown，圖片可顯示。
- 隔離測試 vault 使用假 CLI 建立第二版本；瀏覽器成功預覽 1 份筆記、展開第 2 行替換差異、套用並建立備份。磁碟讀回確認 wikilink image 已改為目的 URL，舊版仍在版本表。
- 清單掃描曾誤收程式碼範例的 `xxx.png`；已修正 parser、加入回歸測試，並將本輪產生的假資產移到本機 tmp 保留。原筆記未修改。
- 獨立 review 另重現並修復兩項問題：回復多檔途中出現的新修改會在逐檔寫入前檢查並停止；上傳成功後原圖遭移除時，補救紀錄直接使用已捕獲 URL／SHA。新增 3 項回歸測試涵蓋部分回復、寫入失敗與安全重試。

## 實測界線

隔離瀏覽器的還原確認框造成控制工具逾時，因此不宣稱還原按鈕已通過完整瀏覽器 E2E；後端還原與原位元組保留已有單元測試，HTTP 測試另驗證存取保護、讀取與修改回應。未真的上傳新醫學圖片，亦未刪除遠端圖片。新版上傳及去重目前由假 CLI 測試覆蓋；遠端歷史讀取則已實測成功。

圖稿仍待醫師覆核，尚未整合正式網站或發布。操作方式見 `docs/image-asset-manager.md`。
