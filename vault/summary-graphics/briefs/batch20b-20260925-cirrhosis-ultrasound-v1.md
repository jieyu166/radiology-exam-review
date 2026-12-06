---
publish: false
status: image-generated-needs-physician-review
date: 2026-09-25
source_concept: cirrhosis-ultrasound
source_sha256: eafadd031f56f453f4b7a4b873f34d0866244999b6a9f8bbe9c49c597b3f96f0
generation_method: builtin-imagegen
---

# 肝硬化超音波｜形態＋門脈高壓

![[summary-graphics/images/batch20b-20260925-cirrhosis-ultrasound-v1.png]]

來源筆記：[[concepts/cirrhosis-ultrasound]]

圖片管理：[[summary-graphics/assets/asset-99540053c70c062c]]

相關題目：[[questions/2021/2021-106|2021-106]]

> [!warning] 待醫師覆核
> AI 教學示意，非病例影像；不是醫師核准版本，尚未公開。

## 圖像讀回與覆核重點

尾葉與結節輪廓已標示；肝臟旋轉與尾葉精確解剖請優先覆核。

## 內容取捨

省略餐後 RI 與再生結節細節；圖示僅概念，不冒充超音波。

## 來源紀錄

以下保留原概念筆記的引用以供回查；本輪未重新驗證全部醫學主張，原有查證日期與全文閱讀紀錄不代表本輪重新查證。

[^1]: 2019 交換考詳解；Ahuja A. Diagnostic Imaging: Ultrasound. Amirsys; 2007. p 1-10~1-13。
[^3]: *Cirrhosis*. Radiopaedia.org，rID 1131，DOI [10.53347/rID-1131](https://doi.org/10.53347/rID-1131)（Gaillard F, Knipe H, Silverstone L, et al.；last revised 11 Jun 2026；實際查證 accessed 2026-07-10）——超音波表面結節 88% 敏感、82–95% 特異，粗糙不均勻回音、caudate/right lobe ratio >0.65（尾葉相對肥大）、門脈高壓 Doppler 徵象（門脈擴張>13mm、流速<15cm/s、reversal/to-and-fro、脾腫大、腹水）；再生結節回音特徵（isoechoic/hypoechoic＋薄 echogenic 纖維脂肪邊界）與肝硬化餐後 RI 上升被鈍化，另據官方 2021 詳解（Ahuja DI: Ultrasound 及肝血流動力學文獻）——正解選項 C 之錯即在把 echogenic border 誤述為 hypoechoic border。
[^2]: **Tier 1** Tchelepi H, Ralls PW, Radin R, Grant E. *Sonography of diffuse liver disease*. J Ultrasound Med 2002;21(9):1023-32（據 PubMed，DOI [10.7863/jum.2002.21.9.1023](https://doi.org/10.7863/jum.2002.21.9.1023)；實際查證 accessed 2026-07-04）——回顧瀰漫性肝病超音波，明列肝硬化診斷須合併 nodular liver surface、**decreased right lobe–caudate lobe ratio**（即 caudate 相對肥大）與門脈高壓間接徵象（側枝、脾腫大），並指出 increased echogenicity 對脂肪肝敏感、超音波敏感度/特異度不完美，直接佐證形態學三聯、caudate hypertrophy 與判讀限度之考點。原「Ahuja DI: Ultrasound」弱來源已由本次 DOI Tier 1 查核升級。
[^4]: **Tier 1** Di Lelio A, Cestari C, Lomazzi A, Beretta L. *Cirrhosis: diagnosis with sonographic study of the liver surface*. Radiology. 1989;172(2):389-392. DOI [10.1148/radiology.172.2.2526349](https://doi.org/10.1148/radiology.172.2.2526349)（RSNA 正文查證 accessed 2026-07-10）——以高頻小零件探頭檢查肝表面之結節狀不規則作為肝硬化客觀超音波徵象；佐證概念之「表面結節狀（nodular contour/surface）」為肝硬化核心超音波表現。

## 精確生成提示詞

```text
Create ONE polished landscape 1536x1024 Traditional Chinese Taiwan radiology teaching Summary infographic. White background, navy title, teal accents, clear textbook-style anatomical ILLUSTRATIONS, restrained orange pathological highlights, spacious readable typography. NOT a photograph, NOT simulated diagnostic CT/MRI/US images. No invented facts, no decorative nonsensical labels, no citations to unread websites. Use only the specified medical text. Footer exact「AI 教學示意｜待醫師覆核」. Title「肝硬化超音波｜形態＋門脈高壓」. Illustrated liver with nodular contour, inset coarse texture, enlarged caudate carefully labeled; spleen and ascites small icons. Text「表面結節狀」「實質粗糙不均」「尾葉相對肥大」「脾腫大／腹水／側枝」「回音增強並非肝硬化專一徵象」.
```

## 修正提示詞

```text
無額外修正提示詞。
```
