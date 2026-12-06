---
publish: false
subspecialty:
  - CH
source_concept: acute-interstitial-pneumonia
source_concepts:
  - acute-interstitial-pneumonia
source_sha256: c93eeafd5930c0678598ccd5179a10bf64553dc43bf97b39bc6455435165a0e9
status: image-generated-needs-physician-review
---

# AIP：特發性瀰漫性肺泡損傷

![[summary-graphics/images/remaining-chcv-acute-interstitial-pneumonia-v1.png]]

> [!warning] 內容待醫師覆核
> AI 概念示意圖；非真實病例影像。本輪僅本機產製，未發布。

來源概念：[[concepts/acute-interstitial-pneumonia]]

## 範圍與圖中文字

- AIP 對應特發性 DAD，呈急性呼吸衰竭。[^1]
- 雙側磨玻璃與實變；組織化可有牽引性支氣管擴張與結構扭曲。[^1]
- 與 ARDS 影像重疊，須排除已知誘因；不是人人必然進入蜂窩肺。[^1]

## 來源查核

[^1]: https://www.thoracic.org/statements/resources/respiratory-disease-adults/idiopathic1-19.pdf；2026-09-09 公開文章索引與既有概念筆記交叉閱讀。未宣稱取得付費資料庫全文。

## 醫師覆核題目



## 圖像讀回 QA

已逐張視覺讀回，圖文未裁切，核心分布與限制清楚；示意非真實病例，內容待醫師覆核。

## 精確生成 prompt

內建 imagegen，單張生成。

```text
繁體中文放射教學圖白底深藍青綠，標題「AIP：特發性瀰漫性肺泡損傷」。上方醒目「急性呼吸衰竭＋排除已知原因」。左卡標「急性影像」，平面雙肺淡色磨玻璃斑塊及較深色下方依賴區斑塊，字「雙側 GGO／實變」。右卡「組織化／纖維化改變」，純幾何網線和擴張管道示意，字「可出現牽引性支氣管擴張」「結構扭曲」。兩卡不要病程必然箭頭。底部對照文字「AIP：特發性 DAD」「ARDS：臨床症候群，影像可高度重疊」。最後提醒「先排除感染、藥物、CTD 等已知病因」「也需考慮既有 ILD 急性惡化」。不要蜂窩肺必然終點，不提供治疗或死亡率。頁腳「概念示意，非真實病例影像｜內容待醫師覆核」。
```
