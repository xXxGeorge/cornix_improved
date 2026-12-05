# Cornix · 我的 ZMK 配置

Cornix 分体键盘的原生 ZMK 配置，按当前 Kanata 的逻辑字母位置适配，不复制普通键盘左右各外移一列的布局。基于 [hitsmaxft/zmk-keyboard-cornix](https://github.com/hitsmaxft/zmk-keyboard-cornix)，HRM 参考 [urob/zmk-config](https://github.com/urob/zmk-config)，通过 GitHub Actions 构建。

![基础键位](images/keymap/base.svg)

## 键位与层

| 编号 | 层 | 进入方式 |
| --- | --- | --- |
| 0 | Base | 默认；BT+H |
| 1 | Arrows | 左中拇指长按，轻按仍为 Esc；BT+M |
| 2 | Navigation | 右中拇指长按，轻按仍为 Space；原 Caps 位置长按；BT+逗号 |
| 3 | Symbols | 同时激活 Arrows 与 Navigation，通常为双中拇指；BT+句号 |
| 4 | Origin | BT+J，发送普通键码供 Kanata 接管 |
| 5 | Number | BT+K；原数字层 tap-dance |
| 6 | Mouse | BT+L，使用 Navigation 的鼠标键位和常速 |
| 7 | Function | 左手右侧拇指长按；BT+U |
| 8 | Mouse Fine | Navigation 或 Mouse 下按住 `;` |
| 9 | Bluetooth and Layers | 按住原 BT 键（位置 40） |

右旋钮按压输出当前层编号 `0`–`9`，使用普通数字键，受 Shift 等修饰键影响。左旋钮旋转调音量，右旋钮旋转滚动；其他拇指与外围键保留 Cornix 原绑定。

ZMK 优先使用编号较高的激活层。Symbols 使用原生条件层，松开左中拇指退回 Navigation，松开右中拇指退回 Arrows；全部松开回到 Base。BT+句号通过同时激活 Arrows 和 Navigation 固定进入 Symbols，BT+H 退出。原 Caps 入口也激活 Navigation，因此它与 Arrows 同时激活也会进入 Symbols。

右中拇指在 Base 仍使用 200 ms balanced hold-tap；在 Arrows 中轻点右中拇指输入空格。保持左中拇指按住，再按右中拇指并敲下符号键，会立即按长按处理；只按住双拇指时，右键达到 150 ms 后进入 Symbols。原生实现不包含 Kanata 按物理键状态逐事件重路由的机制，极快的双拇指交错需实机核验。Number 和 Function 等高层仍按原优先级覆盖较低层；Number 下请使用 BT 选择其他主层。

<details>
<summary>展开全部 10 层键位图</summary>

![全部键位层](images/keymap/layers.svg)

</details>

图中大字为轻按或主要动作，小字标注长按或双击；`▽` 表示继承激活的下层，`—` 表示无动作。编号是 50 个逻辑位置，包含编码器和辅助键，布局为示意图。

### Arrows 与 Symbols

Arrows 上排 Q–P 为 `1`–`0`；主行 A/S/D/F/G 为波浪号、反引号、Left Shift、Right Shift、Esc，H/J/K/L 为左/下/上/右，分号位置为 Tab。Symbols 上排改为对应的 Shift 数字符号，分号位置为右圆括号；其他主行功能与 Arrows 相同。底排恢复 Z/X/C/V/B、N/M/逗号/句号/斜杠。

**Arrows 和 Symbols 的右侧 Enter：单击切换 Caps Lock，180 ms 内双击切换 Caps Word。** 单击需等待双击窗口结束。Caps Word 为后续字母加 Shift，输入空格等非延续键时退出，不发送多余 Enter 或 Caps Lock。原生 [ZMK Caps Word](https://zmk.dev/docs/keymaps/behaviors/caps-word) 没有 Kanata 的 2000 ms 空闲退出参数。

### Navigation 与鼠标

- Q / A：Shift+Tab / Tab；Z/X/C/V：Command+Z/X/C/V。
- Y/U/I/O：Home、Page Down、Page Up、End。
- H/J/K/L：鼠标左、下、上、右；底排 N/M/逗号/句号恢复普通字符。
- W / R：鼠标右键 / 左键；E / D：向下 / 向上滚动；S/F：向左 / 向右滚动。
- 按住 `;` 进入 Mouse Fine：鼠标移动仍在 H/J/K/L，点击、滚轮和其他单键位置与 Navigation 一致；N/M/逗号/句号/斜杠输出普通字符。松开 `;` 恢复正常速度。Mouse Fine 不启用 combos。

指针无加速，每 10 ms 水平 12、垂直 8 个 HID 单位；精细模式两轴每 10 ms 2 个单位。键盘滚轮每 90 ms 输出 3 个单位，约 33.33 单位/秒。编码器滚动保留原设置。系统加速、蓝牙调度及 Kanata 的系统事件接口可能造成实际手感差异。

### Home Row Mods 与 combos

Base 的 A/S/D/F 按住为 Alt/Ctrl/Shift/GUI，J/K/L/分号按住为 GUI/Shift/Ctrl/Alt。HRM 使用 balanced、异手释放判定；长按 280 ms，快速重复 175 ms，输入前空闲保护 150 ms。实体 Shift 保留。

![Combos](images/keymap/combos.svg)

按 Base 字母位置识别：

| 组合 | Base 轻按 | Base 长按 | Arrows / Symbols / Navigation |
| --- | --- | --- | --- |
| W+E | `_` | 同轻按 | `_` |
| E+R | `=` | 同轻按 | `=` |
| W+E+R | Enter | 同轻按 | Enter |
| U+I | `+` | 同轻按 | `+` |
| I+O | `-` | 同轻按 | `-` |
| U+I+O | F13 | 同轻按 | F13 |
| S+D | 单引号 | Ctrl+Shift | 双引号 |
| D+F | 反斜杠 | GUI+Shift | 竖线 |
| J+K | `[` | GUI+Shift | `{` |
| K+L | `]` | Ctrl+Shift | `}` |

上排组合窗口 Base 为 22 ms，其他三层为 25 ms；主行为 18 ms。Base combo 有 150 ms 空闲保护，其他三层无此限制。S+F、J+L 保留独立 HRM，任一组合参与键释放即结束组合。其他层不启用 combos。

Kanata 动态绕过空闲保护、已激活修饰键时改变 HRM 判定的逻辑没有完整移植，当前仍采用原生 ZMK 的固定保护规则。Base 连续符号组合需留出空闲时间；连续输入可用 Arrows 或 Symbols。

### 蓝牙

按住 BT 键，左侧位置 38、24、12 分别选择蓝牙配置 0、1、2。右侧按 Number 九宫格选层，H 为 0，M / 逗号 / 句号为 1–3，J / K / L 为 4–6，U 为 7。

### Origin 与 Kanata

按 BT+J 进入 Origin，按 BT+H 返回 Base。Origin 的字母区直接发送 QWERTY，上三行最右键分别为反斜杠、Enter、Right Shift。左侧底排从最左向右依次为 Left Control、Left Option、BT 层入口。右侧三个外围键从内向外为 Right Command、Right Option、Right Control。左手三个拇指从左到右为 Left Shift、Left Command、F13，右手为 Backspace、Space、Right Shift，均在按下时直接生效。

使用 Origin 时，请让 Kanata 接收 Cornix，并使用与上述物理键码对应的配置。如果配置中有 `macos-dev-names-exclude ("Cornix")`，需要先调整该排除规则。切层不会改变设备名称；回到原生 ZMK 映射时，请让 Kanata 对 Cornix 直通或恢复排除，以免重复映射。

## 构建与刷写

推送固件配置后会直接编译。需要运行原生按键事件回归测试时，在 GitHub 的 **Actions → Native ZMK event regression tests → Run workflow** 选择分支并运行。运行详情的 Artifacts 中可下载 `keymap-test-logs`。首次使用时请先将该工作流提交到默认分支。


本仓库同时包含配置和 Cornix 板级模块。[config/west.yml](config/west.yml) 声明 ZMK 与模块依赖，[build.yaml](build.yaml) 声明构建目标。当前基线为 **ZMK `main` / Zephyr 4.1**；依赖跟随 manifest 中的分支，并未固定到单一提交。

在 [Actions](https://github.com/xXxGeorge/cornix_improved/actions) 运行 **Build ZMK firmware**，完成后下载 `firmware` artifact：

| 文件 | 用途 |
| --- | --- |
| `cornix_left_default_nosd.uf2` | 左半主机，包含当前键位 |
| `cornix_right_nosd.uf2` | 右半从机 |
| `cornix_reset.uf2` | 专用 settings-reset 固件 |

让对应设备进入 UF2 模式，复制匹配的固件后重启。日常更新键位不需要清除蓝牙配对。需要清除绑定时，先给相关角色刷入匹配的 settings-reset 固件，再刷回正常固件，最后同时重启两半并重新连接。

当前默认构建为左右分体并启用 `cornix_indicator`。仓库也保留 dongle 支持：`cornix_ph_left//zmk` 为左侧从机，`nice_nano//zmk` 配合 `cornix_dongle_adapter` 作为中央 dongle；按硬件需要再叠加显示 shield。仅在 dongle 板没有提供 `zephyr,display` 时使用 `cornix_dongle_eyelash`。

### 开发与兼容性约定

- 板名使用限定形式：`cornix_left//zmk`、`cornix_right//zmk`、`cornix_ph_left//zmk`、`nice_nano//zmk`。保留旧板型定义。
- nice!nano dongle 和 reset 构建的最终 `.config` 必须有 `CONFIG_NVS=y`、`CONFIG_SETTINGS_NVS=y`，不能有 `CONFIG_SETTINGS_NONE=y`，否则可能丢失蓝牙身份。
- Cornix 自 v2.3 起使用 no-SoftDevice 闪存布局。涉及 `nrf52840-nosd`、旧固件或 bootloader 恢复时，请遵循 [恢复指南](bootloader/README.md)，不要混刷角色或闪存布局。
- DYA Studio 的 BLE 管理、电池历史、settings RPC 和运行时输入处理器模块在 manifest 中声明，ZMK Studio 作为共享 RPC 通道。动态保存过的键位可能覆盖新固件默认映射；需要时在 Studio 中恢复固件默认键位。
- RGB shield 在没有持续指示或动画时延迟 1000 ms 关闭灯珠电源；持续点亮仍会耗电。

## 自定义

| 文件 | 内容 |
| --- | --- |
| [cornix.keymap](config/cornix.keymap) | 各层、鼠标与编码器绑定 |
| [kanata-behaviors.dtsi](config/includes/kanata-behaviors.dtsi) | HRM、层切换与 tap-dance 行为 |
| [kanata-combos.dtsi](config/includes/kanata-combos.dtsi) | 组合键的位置、输出及适用层 |
| [kanata-timing.h](config/includes/kanata-timing.h) | 时间参数和层编号 |
| [cornix54.h](config/includes/cornix54.h) | 50 个逻辑位置的名称 |
| [images/keymap](images/keymap) | 当前键位成品图 |

以 `.keymap` 和 `.dtsi` 为键位来源；旧 JSON 编辑器数据没有同步当前布局，不应反向覆盖它们。`cornix42.keymap` 保留为独立的备用配置。

当前工作副本的绘图工具保存在被 Git 忽略的 `.local/keymap/render.py`。修改键位后运行 `python3 .local/keymap/render.py`，即可重新读取层、行为、位置和 combo 定义，更新三张 SVG；只提交成品图即可。脚本依赖 Python 3 和 clang，无需 ZMK SDK。该本地脚本不随仓库克隆分发；新增不认识的行为会原样显示绑定，需要补充显示规则。

## 致谢

- [urob/zmk-config](https://github.com/urob/zmk-config)：timeless HRM 思路与配置组织方式。
- [hitsmaxft/zmk-keyboard-cornix](https://github.com/hitsmaxft/zmk-keyboard-cornix)：Cornix 板型、shield 和恢复资料。
- [ZMK](https://zmk.dev/docs/) 与 [Kanata](https://github.com/jtroo/kanata)：固件行为与键位设计的基础。
