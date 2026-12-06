# 追加三篇 QA — 2026-09-06

完成 CG v1、diabetic striatopathy v2、SDE v1，均實際讀回生成圖。使用內建 imagegen，各自精確 prompt 已保存為 `*-final-prompt.txt`；DS 編修另見 `hemichorea-hemiballism-final-edit-prompt.txt`。

- CG：五點文字完整；引用 Neurology 2015 原始病例圖說補足 FLAIR、fat-sat 與 DWI。本圖為岩尖病灶骨塊示意，明示非解剖比例，不另加 DDx。
- DS：v1 上方核團相對位置不準，拒用；v2 改為抽象單側紋狀體示意。CT/T1 小圖是訊號示意，非真實病例。對側不自主運動的文字保留，無身體左右側圖造成反轉。
- SDE：膿液位於顱骨內、腦外；DWI 高／ADC 低示意一致。五句完整，嬰兒與大兒童背景依 Wong2004 縮限，不保留未讀回的成人及術後概括句。

來源完整連結與讀取限制記錄於各 brief。本輪原始三個 PMC URL 開啟遇 CAPTCHA，改讀搜尋索引正文與官方期刊 HTML，未登入、未下載 PDF；沒有宣稱已重讀整篇原 concept。

`verify_finish3.py` exit 0：count 3、errors []，三個原 concept SHA-256 不變，圖片／concept wikilinks 皆有效。醫師覆核狀態仍待完成。
