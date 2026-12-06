# NR 前半圖像讀回 — 2026-09-06

本輪範圍 18 篇，18 張選定圖皆已用影像工具實際開啟或讀回生成結果，並確認 brief 的圖片嵌入與來源概念連結。完整清單與 SHA-256 見 `front-half-image-manifest.json`。

## 本輪新增

- Facial nerve schwannoma v1：採展開路徑圖，依序 labyrinthine → geniculate ganglion → tympanic → mastoid，明示非解剖比例；避免先前顳骨解剖錯誤。
- Glutaric aciduria type 1 v1：DNA 圖示不作家系機率暗示；外側裂寬大、基底核與白質分圖；保留「可有／可見」。
- Hemimegalencephaly v1：單側半球、同側腦室增大與皮質異常；對側偏癱文字未誤改同側。
- Fahr disease v3：首版及第一次編修都漏掉「副」，不能採用；第二次將「副甲狀腺低下」獨立加大後讀回正確。只嵌入 v3，v1/v2 列拒用版本。

以上採內建 imagegen；確切文案及修訂 prompt 留在同資料夾 `*-final-prompt.txt`、`fahr-disease-final-edit*-prompt.txt`；hemimegalencephaly 使用既有 `hemimegalencephaly-imagegen-prompt.txt`。

## 既有圖再次核對

- ALS：Bright tongue 欄包含「舌肌 T1 高訊號」與慢性去神經後脂肪取代；未落入 Motor band 欄。
- CCF：ICA 與海綿竇 leader 端點正確；SOV 前向引流圖與 CN VI 文字保留。
- Microbleeds：CAA 點位為周邊；高血壓／DAI 為分布概念示意，並非同一層 MRI。完整分布仍依文案，不能把圖上未畫到的胼胝體當成不受累。
- Aicardi：胼胝體以缺如虛線呈現，三主徵附「不一定全部具備」。
- Anti-NMDAR：MRI 可能正常、CSF 抗體與不能單憑影像確診的限定保留。
- Arterial dissection：急性期不要求 T1 一律高；亞急性 crescent 與壁內血腫位置核對。
- AT/RT：常有 SMARCB1／INI1 失活、幕上幕下皆可與 CSF 播散限定保留。
- Angioinvasive aspergillosis：強化與 DWI 多變、不能單憑模式排除，文字完整。
- Cerebral proliferative angiopathy：夾雜正常腦實質與 compact AVM 對照，保留較少以出血起病。
- Corpus callosum dysgenesis：Probst 為縱走不跨中線抽象示意；脂肪瘤小圖只代表相關合併病灶，並非完整胼胝體缺如病例圖，醫師應覆核此圖面取捨。
- Dural AVF：皮質靜脈逆流風險與 transverse–sigmoid 文字核對；採剖開示意，不作精確手術解剖圖。
- EV71：前角與腹側神經根標示一致。
- Facial fracture complications：SOFS 與 apex 另累及 CN II 的差異保留。
- GBM vs PCNSL：實質腫瘤 ADC 通常較低及免疫正常者限定完整。

## 驗證

`verify_front_images.py` 本輪執行 exit 0：18 張、0 個失效連結、0 個來源 SHA-256 差異、每 brief 1 張選定圖片。`git diff --check` exit 0；另有既有考題 CRLF 提醒。

本輪沒有修改原 concept，也未解除醫師覆核狀態。以上屬 AI 文字與圖面讀回，尚非醫師核准發布。
