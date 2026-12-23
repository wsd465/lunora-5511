# LUNORA · 面霜广告

**BB-0357/2730 · #5511**　60 秒 · 1920 × 1080 · 24 fps · Blender 4.5.3 LTS

[1080p 正片](BB-0357/07_output/Lunora_60s_1080p24.mp4) · [10 秒高清试片](Trial/Lunora_SH010_10s.mp4) · [60 秒审看版](BB-0357/08_preview/Lunora_60s_review.mp4) · [分镜表](BB-0357/shotlist.csv) · [复验索引](BB-0357/08_preview/delivery_checklist.md)

![六镜首、中、尾画面](BB-0357/08_preview/Lunora_Contact.jpg)

相机绕罐一周，窄条高光扫过青釉、金圈和白瓷。镜头沿罐身字标移向盖顶花瓣，旋盖升起后贴近膏体纹理，最后回到正面。

## 单镜编辑

可直接用 Blender 4.5.3 LTS 打开 [SH010](BB-0357/01_project/SH010.blend) 至 [SH060](BB-0357/01_project/SH060.blend)。每个场景的模型、程序材质、灯光、相机、产品骨骼和台座刚体缓存均在工程内。选择 Orbit 调整环绕角度，移动 Sweep | strip 改变高光位置。第四、五镜的 Lid 骨骼控制旋盖。

[交付说明](BB-0357/交付说明.md) · [工程清单](BB-0357/manifest.json) · [素材及许可](BB-0357/02_assets/素材及许可.csv) · [创作与权属](BB-0357/rights_and_licenses.md)

## 恢复完整工程

单镜工程和正片可直接下载。两套剪辑还需要原始音轨，图序剪辑还需要 1,440 张 16 位 PNG。请使用 [v2.0 的源码包](https://github.com/wsd465/lunora-5511/archive/refs/tags/v2.0.zip) 和[同版本的分卷附件](https://github.com/wsd465/lunora-5511/releases/tag/v2.0)。分卷内含完整交付目录，主包中还有同帧重渲图和控制器核对图。

1. 解压源码包，保持 BB-0357 目录、restore.py 和 parts.json 在同一层。在该目录打开终端，使用 Python 3.11 或更新版本，预留 36 GB 空间。
2. 运行 `python -I restore.py ./restored`。脚本无需登录，按清单下载 657 个分片，共 10,970,183,719 字节。它会验证每片、合并七个 ZIP、解压并核对完整项目。网络中断后可在相同目录重跑。
3. 已下载所有分片时，保留原始文件名，将它们放在同一目录，运行 `python -I restore.py ./restored --parts-dir ./parts`。完成后可用 `python -I restore.py --check ./restored/BB-0357` 复检。

| 用途 | restored/BB-0357 下的路径 |
| --- | --- |
| 六个独立场景 | 01_project/SH010.blend 至 SH060.blend |
| 成片与图序 | 07_output/Lunora_60s_1080p24.mp4 和 04_render 下六个子目录 |
| 场景剪辑 | 05_edit/Lunora_60s.blend |
| 逐帧剪辑 | 05_edit/Lunora_PNG_Master.blend |
| 配乐、拟音和混音 | 06_audio 下的三份 WAV |
| 同帧对照 | 08_preview/Reference 和 08_preview/Reproduced |

## 核验

[实际运行记录](verification.txt) · [分片清单](parts.json) · [七卷校验值](Volumes.sha256) · [交付文件索引](BB-0357/02_assets/合同附件_文件对应表.csv) · [重渲比对](BB-0357/08_preview/Checks/reproduction.csv)

在项目恢复后，从源码包根目录运行以下命令。请将 Blender 4.5.3 LTS 和 FFmpeg 加入可执行文件搜索路径。工程检查会在 checks 目录写入结果，不会覆盖场景。

```text
blender -b --factory-startup --python-exit-code 1 -P audit.py -- ./restored/BB-0357 checks complete
python -I check_media.py ./restored/BB-0357
```

本项目公开供约定用途的交付与核验。创作过程、素材来源和使用范围见[权属说明](BB-0357/rights_and_licenses.md)。
