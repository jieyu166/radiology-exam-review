---
publish: false
source_concept: axillary-lymph-node-levels
source_sha256: 195f98278de357148900997dd42548372226bbeed6565ee97acf34598ea8c0a6
status: image-generated-needs-physician-review
---

# 腋窩淋巴結 Level I–III

![[summary-graphics/images/remaining-bph-axillary-lymph-node-levels-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/axillary-lymph-node-levels]]

相關題目：[[2020-349]]

## 圖中文字與來源

- 以胸小肌定界：I 外下、II 深面後方、III 內上。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [腋窩淋巴結 Level I–III 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC9454572/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

已核對 I 在外側邊緣外、II 在兩側邊緣之間且位於深面、III 在內側邊緣外。刪除初版額外加入的 II 下方混淆文字並補回待覆核頁腳。此圖為位置關係示意，無病理分期暗示。

## 完整 imagegen prompt

```text
Traditional Chinese medical education infographic landscape16:9 white navy teal. Title「腋窩淋巴結：Level I–III」 subtitle「以胸小肌 pectoralis minor 為界標」. Main schematic is explicitly abstract axial relation map: horizontal broad pink muscle oval centered upper middle labelled 胸小肌. Two vertical dashed lines from its left and right margins divide space into three bands. Top orientation 左方外側 / 右方內側; front anterior at TOP and deep posterior BOTTOM. Blue cluster I to LEFT outside left muscle margin; yellow cluster II directly BELOW muscle, BETWEEN its margins; teal cluster III RIGHT outside right muscle margin. Labels no ambiguity I/II/III. Under three matching cards exact 「Level I｜外側／下方」「Level II｜深面／後方」「Level III｜內側／上方」. Bottom note「先定位胸小肌，再描述淋巴結層級」 footer「關係示意，非實際切面比例｜待醫師覆核」. No full torso or extra vessels, no staging or malignant signs.
Edit:
Remove the three extra explanatory paragraphs in the bottom cards completely. Keep only their headings Level I｜外側／下方, Level II｜深面／後方, Level III｜內側／上方. In top corners change 左方外側 to simply 外側 and 右方內側 to simply 內側. Keep all diagram positions, labels, title, source-free footer unchanged. No new text.
Edit 2:
Keep the current diagram and exact labels. Shrink the three bottom cards to fit just their headings (remove blank card interiors). Add clearly legible bottom footer text「關係示意，非實際切面比例｜待醫師覆核」. Preserve title and all anatomy. No additional text.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
