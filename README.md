# 7-Zip on GitHub
7-Zip website: [7-zip.org](https://7-zip.org)

## 7-Zip LZ4（KartNid 构建）

支持标准 `.lz4` 文件与 `.7z` 中的 LZ4 压缩方法，基于官方 7-Zip 26.07。

- [下载最新版本](https://github.com/KartNid/7zip-lz4/releases/latest)：Windows x64 安装版、便携版和 Linux x64 命令行版。
- Windows 安装版和便携版包含官方全部 93 个语言资源，支持简体中文、繁体中文等；在 **工具 → 选项 → 语言** 中切换。
- 安装时可选添加原生右键菜单，支持自定义安装路径；Windows 11 中可能位于 **显示更多选项** 下。
- 安装向导支持英文、简体中文和繁体中文，默认按系统界面语言选择。
- 新增 **智能解压至此**：按包内目录结构选择目标文件夹，自动解开压缩流和 TAR 两层；[使用说明](docs/smart-extract.md)。
- 智能解压复用已有同名文件夹；文件重名时可跳过、覆盖或重命名，并可应用到全部文件。
- [安装、升级与构建说明](docs/windows-install.md) · [更新日志](CHANGELOG.txt)
- 已合并上游 26.07 的 ISO、CRAMFS 与 CPIO 支持改进及错误、漏洞修复；[合并检查记录](docs/upstream-26.07.md)。

```console
7zz a -tlz4 output.lz4 input
7zz a -m0=LZ4 output.7z input
7zz x -smart bundle.tar.gz -ooutput
```

## 许可范围

KartNid 独立编写的项目说明、更新日志、发布说明和测试采用
[MIT + No Capture（MITNC-1.1）](LICENSE)。具体文件以 LICENSE 中的清单为准。
[协议第 2 条](https://github.com/the-shop/mitnc/blob/8dea197056e82416279401cd7223d6ff8ad0f198/LICENSE)
根据模型训练、研究限制和访问条件等行为界定排除对象，并列明例外。
未被排除的用户可按协议商用。再分发时须保留完整许可文本、版权声明、SPDX 标识及相关署名和权利管理信息。

7-Zip 程序及其修改（包括智能解压和 LZ4 集成）继续遵循
[7-Zip 许可说明](DOC/License.txt)、[LGPL](DOC/copying.txt) 和适用的
[unRAR 限制](DOC/unRarLicense.txt)。[LZ4 库](C/Lz4/LICENSE-lz4.txt)和其他第三方材料保留原许可。
