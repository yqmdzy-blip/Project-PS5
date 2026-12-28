# Project PS5

**基于 [TEQUILA](https://github.com/recompdev/tequila) 的 Windows 游戏启动器**，使用 Python、PyQt6 和 Qt Quick 构建。通过全屏界面管理 TEQUILA 设置、启动游戏，在游戏结束后返回主界面。也支持本机 Steam 游戏和自定义 EXE。

An independent Windows launcher for [TEQUILA](https://github.com/recompdev/tequila). Configure the backend separately before starting Project PS5.

## 与 TEQUILA 的关系

启动游戏使用官方启动器的 `--play` 参数。预编译通过 `tequila.exe prepare-shaders` 执行。Project PS5 不包含 TEQUILA、游戏文件或固件。请从[上游发行页](https://github.com/recompdev/tequila/releases)获取后端，并只使用自己有权使用的游戏和素材。

本项目与 Sony、PlayStation、Rockstar Games、Valve 或 TEQUILA 团队无官方关联，不模拟 PS5 固件，不提供 PSN 服务。请只使用自己有权使用的游戏和素材。

## 主要功能

- 全屏启动、用户选择、动态背景、焦点动画、控制中心及截图。
- 键鼠和手柄导航，支持 Xbox 按键提示。手柄功能依赖本机驱动、XInput 或 SDL3。
- 读取本机 Steam 库和自定义程序，跟踪游戏窗口并在退出后返回。
- TEQUILA 画质设置、HDR、性能提醒、着色器预编译、保存前备份及配置冲突检查。
- 12 种界面语言。部分提示仍可能显示中文或来自后端的原文。

## 下载与安装

[Windows x64 安装包、便携 ZIP 和源码](https://github.com/yqmdzy-blip/Project-PS5/releases/latest) · [安装说明](INSTALL.md)

0.8.1-TQ 改用 TEQUILA。首次启动选择配置好的后端目录。支持原生和一般模式、Xbox 手柄与游戏窗口跟踪。设置中的版本检查只显示上游最新正式版并提供发布页入口，不会下载或覆盖定制后端。旧版 VODKA 用户可继续使用 [0.7.3](https://github.com/yqmdzy-blip/Project-PS5/releases/tag/v0.7.3)。

## 构建与运行

使用 Windows 10/11 x64 和 Python 3.10 x64。需要一个已配置好的 TEQUILA 安装目录，即使只浏览主界面也会读取其配置。当前对接版本为 [v0.8.1](https://github.com/recompdev/tequila/releases/tag/v0.8.1)。

1. 在 TEQUILA 自带启动器里配置游戏、数据和缓存路径，保存设置。确认安装目录内有 launcher-config.json、tequila-launcher.exe、tequila.exe 和可用的游戏配置。
2. 在 PowerShell 中执行以下命令。把示例中的 D:\Games\Tequila 换成本机的 TEQUILA 安装目录。

~~~powershell
git clone https://github.com/yqmdzy-blip/Project-PS5.git
Set-Location Project-PS5
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:PROJECT_TEQUILA = 'D:\Games\Tequila'
.\build.ps1
.\output\ProjectPS5\ProjectPS5.exe
~~~

PROJECT_TEQUILA 在上面的示例中仅对当前 PowerShell 会话生效。未设置时，首次正常启动会提示选择 TEQUILA 目录。请将整个 output\ProjectPS5 文件夹一起保留。重新构建会重建该目录，**请先备份 UserData，或把构建结果复制到独立目录使用**。

开发模式可通过以下命令运行。测试使用临时配置及模拟的 Steam 状态，无需启动游戏。

~~~powershell
.\build.ps1 -AssetsOnly
python -m unittest discover -s tools -p "*_tests.py"
python src/main.py
~~~

## 操作

| 操作 | 键盘 |
| --- | --- |
| 导航 / 确认 / 返回 | 方向键 / Enter / Esc |
| 控制中心 / 主页 | Tab / Home |
| 设置 / 截图 | F1 / F12 |
| 切换栏目 | Q / E |
| 电源菜单 | P |

设置 → TEQUILA → 屏幕和视频包含 HDR 和性能提醒。选择保存会修改本机 TEQUILA 配置。请先退出游戏及原版启动器。备份位于 UserData/backups。

## 隐私和发布范围

默认使用本地用户。可选的 Google 登录需要自行创建桌面 OAuth 客户端，将下载的 JSON 保存在 UserData/google-client.json。只在主动登录时使用 Google 服务。请勿提交客户端配置、头像、账号资料、截图、日志或存档。开发模式的 UserData 位于 resources 下，打包版位于 EXE 旁。

公开版不包含私人游戏介绍、封面、第三方字体、后端修改版或授权解锁选项。音效、图标和粒子贴图由 tools 中的脚本生成。游戏封面可由本机 Steam 缓存加载。请勿在问题报告中上传未经脱敏的配置或日志。

## 许可

本仓库的启动器源码采用 [GNU GPL v3.0 only](LICENSE)。TEQUILA、PyQt6、Qt、SDL3、PyInstaller 等独立项目保留各自的许可证。仓库发布源码，若重新分发编译程序，请检查依赖的许可、声明和对应源码要求。
