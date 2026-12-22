# 命名

## 产品名

- 格式固定为 **`<名称> Shell`**：一个名称、一个空格、首字母大写的 Shell。
- 名称首字母大写：`Browser Shell`、`Notes Shell`。
- 名称是缩写时全部大写：`DSH Shell`。命令行里的命令名（比如 `dsh web`）照原样小写，那是命令，不是产品名。
- 名称用一个词，最好是用户本来就这么叫的东西。不用 “X”、不用 “App”，这两个属于母品牌。
- 中文语境里也写英文原名，不翻译成“DSH 壳”。需要解释时写“DSH Shell，DeepSeek Harness 的全端客户端”。
- 名称里不放第三方商标的全名；需要说明来源时写在副标题里。

## 各处的写法

| 用在哪   | 规则                                                                | 例子（DSH）         |
| -------- | ------------------------------------------------------------------- | ------------------- |
| 产品名   | `<名称> Shell`                                                      | DSH Shell           |
| 站点     | `<id>.xshell.app`                                                   | dsh.xshell.app      |
| 仓库     | `appxshell/<id>-shell`                                              | appxshell/dsh-shell |
| 包名     | `@appxshell/<id>`                                                   | @appxshell/dsh      |
| 应用标识 | `app.xshell.<id>`                                                   | app.xshell.dsh      |
| 资源文件 | `<id>-mark.svg`、`<id>-lockup.svg`、`<id>-icon.svg`，深色加 `-dark` | dsh-icon-dark.svg   |

`<id>` 是名称的全小写形式，只用 a 到 z 和数字。产品名用大写，`<id>` 永远小写。

## 平台层

平台层是应用建在上面、但自己不是应用的部分：界面层 ui 和连接层 link。用户不会单独安装它们，所以不叫 `<名称> Shell`。

| 用在哪   | 规则                  | 例子（link）    |
| -------- | --------------------- | --------------- |
| 对外名称 | `<id>.xshell`，全小写 | link.xshell     |
| 站点     | `<id>.xshell.app`     | link.xshell.app |
| 仓库     | `appxshell/<id>`      | appxshell/link  |
| 包名     | `xshell-<id>`         | xshell-link     |

- 句中可以直接写 `<id>`（比如“DSH 嵌入 link”），但不写成 “Link Shell”。
- 平台层不分配产品色、不做应用图标，只用母品牌的黑白灰标志加文字名。
- 平台层里的附属程序用首字母大写的名称，不带 Shell，比如我们运营、也可以自己部署的中继程序 **Link Relay**。

## 母品牌

- 全称 **App X Shell**，每次都写全称，不简写成 “X Shell”。
- 不要写成 “Xshell”、“XShell” 或 “AppXShell”。Xshell 是 NetSarang 的注册商标（终端软件）；名称和标志的对外使用规则见 [TRADEMARKS.zh.md](../TRADEMARKS.zh.md)。
- 背书写法：产品页脚写“App X Shell 出品”，英文 “An App X Shell app”。
