# Project PS5 0.8.1-TQ 安装说明

基于 [TEQUILA](https://github.com/recompdev/tequila) 的独立启动器，需 Windows 10/11 x64。请先在 TEQUILA 原版启动器中设置游戏、缓存和数据路径，并确认能正常进入游戏。对接版本为 0.8.1。安装包不含后端、游戏、存档、模组或登录凭据。

## 选择下载文件

到 [Releases](https://github.com/yqmdzy-blip/Project-PS5/releases/latest) 展开 Assets。Windows 用户任选安装版或便携版，无需 Python。

- **ProjectPS5-0.8.1-TQ-Windows-x64-Setup.exe** 安装程序。运行后选一个可写的空文件夹，点击安装。
- **ProjectPS5-0.8.1-TQ-Windows-x64-Portable.zip** 便携版。完整解压，保持 EXE、_internal、Assets 和 QML 文件的相对位置。不要直接在压缩包里打开。
- **ProjectPS5-0.8.1-TQ-Source.zip** 开发用源码，构建步骤见 README.md。GitHub 自动生成的 Source code 也属于源码。
- **SHA256SUMS.txt** 文件校验值。可在 PowerShell 运行 Get-FileHash .\ProjectPS5-0.8.1-TQ-Windows-x64-Setup.exe 对照。此版本没有 Windows 代码签名。如来源或校验值异常请停止安装。

## 首次启动

1. 双击安装目录中的 ProjectPS5.exe。
2. 选择包含 tequila-launcher.exe、tequila.exe、launcher-config.json 的 TEQUILA 安装文件夹。请勿选择游戏目录。已设置 PROJECT_TEQUILA 环境变量时，优先使用该路径。
3. 按 Enter 或 Xbox A 进入，方向键移动，Esc 或 B 返回。F1 打开设置，Tab 打开控制中心。
4. 需要换路径时，退出程序并改名 UserData\tequila-path.txt，重新打开后再选择。
5. 如需桌面入口，右击 ProjectPS5.exe，在“显示更多选项”中选择“发送到 → 桌面快捷方式”。

## 更新与回退

按 F1 进入 TEQUILA → 检查更新，再选“更新说明”打开上游发布页。这里仅查询版本，不会替换后端、模组或配置。改动设置前请退出游戏及原版启动器，配置备份位于 UserData/backups。

升级 Project PS5 时请保留旧版，在新的空目录安装。退出两个版本后，可将自己的 UserData 复制到新目录。首次从 VODKA 版升级仍需选择 TEQUILA 文件夹。需要继续使用 VODKA 时，打开原来的 0.7.3 即可。不要把前端安装到后端目录。
