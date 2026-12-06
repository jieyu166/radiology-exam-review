---
publish: false
source_concept: dorsal-dermal-sinus
source_sha256: 7ae23fe16767a902f21225068f8602a866e5b4d1f1db7bed6b7d86b9062faf32
status: image-generated-needs-physician-review
---

# Dorsal dermal sinus：背側皮竇

![[summary-graphics/images/remaining-bph-dorsal-dermal-sinus-v1.png]]

> [!warning] 待醫師覆核
> AI 概念示意，非真實病例影像。本輪僅建立本機審核稿。

來源概念：[[concepts/dorsal-dermal-sinus]]

相關題目：[[2022-451]]

## 圖中文字與來源

- 常位於腰薦部，皮膚開口可有竇道向深部延伸。[^1]
- MRI追蹤終點及dermoid／epidermoid、繫留等合併病灶。[^1]
- 可能成為感染通道，導致腦膜炎或膿瘍。[^1]

[^1]: 原概念筆記既有引用；本輪於 2026-09-09 再核對 [Dorsal dermal sinus：背側皮竇 相關來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC4604646/)。來源支持核心示意，未追加原文以外數字。

## 視覺 QA

首版把椎體放在皮膚與脊柱管之間，已棄用；imagegen改成無骨頭的簡化層次示意，避免錯誤解剖。選定版方向、標示及文字清楚；終點為示例，非所有病例相同，待醫師覆核。

## 完整 imagegen prompt

```text
Create 16:9 white opaque Traditional Chinese medical infographic title 'Dorsal dermal sinus：背側皮竇'. Main simple schematic sagittal spinal layers labelled '皮膚', '皮下', '脊柱管', with small skin opening and narrow highlighted tract heading inward toward spinal canal. Place skin on right, spinal canal on left. Clearly label '皮膚開口 → 向深部延伸的竇道'. No detailed vertebral levels, no actual MRI. Right or bottom three cards exact '常見於腰薦部', 'MRI追蹤竇道終點與合併病灶', '可合併 dermoid／epidermoid、繫留'. Caution band '可能成為感染通道：腦膜炎／膿瘍'. Footer '概念示意｜待醫師覆核'. Single clear tract, no claims all tracts penetrate cord, no distinction criteria for simple dimple, no treatment.

EDIT:
Edit previous dorsal dermal sinus infographic. Correct the central anatomy by REMOVING ALL bone blocks, intervertebral discs, vertebral bodies and detailed muscle rendering entirely. Replace central illustration with a plainly schematic layered diagram: vertical skin line at RIGHT, yellow subcutaneous layer middle, teal blue spinal canal capsule at LEFT. A single red thin sinus tract from skin opening on right slopes LEFTWARD into canal edge, no tract through bone or vertebral body. Preserve all existing text, labels and overall white clean style. Add small label '簡化層次示意' above diagram. No detailed spinal cord or nerves necessary.
```

## 醫師覆核

- [ ] 文字及醫學內容
- [ ] 解剖與影像示意
- [ ] 是否需要此概念圖
