# LUNORA 面霜广告复验清单

从项目根目录打开 07_output/Lunora_60s_1080p24.mp4。六镜各 10 秒，分镜时间见 shotlist.csv。以下预览与检查记录均在 08_preview 下。

| 时间 | 镜号 | 画面核对 |
| --- | --- | --- |
| 0–10 秒 | SH010 | 相机环绕一周，条形高光扫过罐身与盖沿，首尾均为正面 |
| 10–20 秒 | SH020 | 观察白瓷、金圈和青釉三种材质的反射差别 |
| 20–30 秒 | SH030 | 从弧面字标移至盖顶，检查花瓣浮雕的轮廓与反光 |
| 30–40 秒 | SH040 | 旋盖上升，罐口和膏体逐渐露出 |
| 40–50 秒 | SH050 | 从膏体旋纹拉远，旋盖落回罐口 |
| 50–60 秒 | SH060 | 镜头回到产品正面，最后两秒保持构图 |

## 画面和声音

- Lunora_Contact.jpg 汇总每镜第 1、120、240 帧。逐镜小样从 SH010_review.mp4 至 SH060_review.mp4，全片小样为 Lunora_60s_review.mp4。
- 按镜号和帧号比对 Reference 下的原图与 Reproduced 下独立重渲的同帧图。Checks/reproduction.csv 记录 18 组重渲及剪辑对照结果。
- Checks/frames.csv 列出全片帧号、镜号、亮度、相邻帧变化与切点。Checks/sequence_pixels.csv 记录各镜图序的解码检查，Checks/media.json 记录视频规格及成片音轨与混音的比对结果。

## 工程和交付文件

- Checks/projects.json 记录六个场景的相机运动、旋盖间隙、刚体烘焙及两套剪辑的依赖检查。测试在同一台电脑上跨盘进行。
- Checks/Controls.jpg 可对照金圈粗糙度和旋盖骨骼修改前后的画面。Checks/controls.json 记录修改值和台座重新烘焙结果。
- 回到项目根目录，按交付说明.md 打开工程。通用验收表.csv 列出核对步骤，rights_and_licenses.md 和 02_assets 下的两份表格列明素材来源、使用范围和合同附件对应文件。用 SHA256SUMS.txt 校验解压内容。
