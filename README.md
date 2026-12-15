# 四川化工职业技术学院双校区三维工程

用 Blender 5.3 打开 **第 42 版**的 [护国校区](Anthem31/Huguo.blend) 或 [酒谷湖校区](Anthem31/Jiuguhu.blend)。两个校区各自独立，图像和字体已打包。仓库根目录的同名模型是早期版本。

## 下载与打开

先安装 Git LFS，并用有权访问此私有仓库的 GitHub 账号克隆。

```sh
git lfs install
git clone https://github.com/phoneshark164-byte/sccti-blender.git
cd sccti-blender
git lfs pull
```

只需要第 42 版工程时，可以在[原始工程包](https://github.com/phoneshark164-byte/sccti-blender/releases/tag/sccti-backup-20261215)下载 `SCCTI_Blender_42.zip`。GitHub 自动生成的 Source code 压缩包可能只包含大文件指针。

| 用途 | 文件和目录 |
| --- | --- |
| 第 42 版 | [建模代码](Anthem31/src/) · [素材](Anthem31/assets/) · [校歌音轨](Anthem31/Anthem.wav) · [复拍说明](Anthem31/复拍说明.md) |
| 模型检查 | [模型全景](Anthem31/模型全景.html) · [逐层核对](Anthem31/逐层核对.html) · [镜头与复核资料](Anthem31/review/) |
| 历史模型 | [早期护国校区](Huguo.blend) · [早期酒谷湖校区](Jiuguhu.blend) · [早期复核版本](review/) · [后续修订版本](Anthem31/review/) |
| 早期项目 | [代码](src/) · [素材](assets/) · [迭代记录](迭代记录.html) · [复拍与依据](复拍与依据.md) |

## 影片

| 影片 | 分辨率 | 时长 | 内容 |
| --- | --- | --- | --- |
| [同心湖畔](Tongxin_4K.mp4) | 3840 × 2160 | 3 分 12 秒 | 含普通话解说等三条音轨 |
| [化作光芒 · 章节版](Anthem31/化作光芒_1080p_章节版.mp4) | 1920 × 1080 | 5 分 06 秒 | 保留恢复版音视频流，补回 121 个章节 |
| [化作光芒 · 恢复版](Anthem31/HuazuoGuangmang_1080p.mp4) | 1920 × 1080 | 5 分 06 秒 | 从本机微信缓存找回的完整视频 |

下载后在浏览器打开 [1080p 镜头索引](Anthem31/镜头索引_1080p.html)，可按楼名检索和跳转。原始索引引用的《化作光芒》4K 母版未找回。其余试拍片、剪辑预览及镜头对照视频在两个 `review` 目录下。

## 原始压缩包与校验

[私有发布页](https://github.com/phoneshark164-byte/sccti-blender/releases/tag/sccti-backup-20261215)保存三个原始 ZIP。克隆仓库不会下载发布附件。

| 下载项 | 原文件大小 | 存放位置 |
| --- | ---: | --- |
| `SCCTI_Blender_42.zip` | 616,608,986 字节 | `Anthem31/` |
| `SCCTI_Blender_41.zip` | 513,716,734 字节 | `Anthem31/` |
| `SCCTI_4K.zip.001`、`SCCTI_4K.zip.002` | 合并后 2,400,345,749 字节 | 仓库根目录 |

把两个分卷放在仓库根目录，运行以下命令。脚本用 Python 标准库合并分卷，保留原件并核对 SHA-256。已有完整 ZIP 时只做校验。

```sh
python restore_archives.py
```

需要核对全部文件时，先将另外两个 ZIP 放入 `Anthem31/`，再运行 `python restore_archives.py --verify-all`。[校验清单](BACKUP.sha256)覆盖 2026 年 12 月 15 日备份的 1,119 个文件，包括 23 份 Blender 文件、12 个视频和 3 个原始 ZIP。后续编辑过的文件会与该清单不同。
