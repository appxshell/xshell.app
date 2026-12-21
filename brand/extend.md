# 新增一个壳

照这七步走，新壳就和其他壳站在一起。

1. **定名称**：按“命名”一章，得到产品名、`<id>`、站点、仓库名。名称首字母大写，缩写全大写。先在规划里确认它不是终端类产品。
2. **选产品色**：一种纯色。和某个外部服务强相关时（像 DSH 对 DeepSeek），可以取那个服务的品牌色；否则从预留色里按顺序取下一个（葡萄紫、草绿、连接青）。要求：在 `paper` 上至少 3:1，深色值在深底上也清楚，和已有产品色在色相上明显不同。
3. **看一眼**：用生成脚本出图，在 16px、32px、64px 下看颜色是否和其他壳分得清。
4. **登记**：在 `brand/products.json` 里加一条：`id`、`name`、`wordmark`、`status`、`color`（`name`、`light`、`dark`）、`domain`、`repo`，以及应用图标用的首字母 `initial` 和两字母代号 `symbol`（代号不要和已有的壳重复）。
5. **生成资源**：如果用到了新字母，先运行 `python3 brand/tools/outline.py brand/products.json Inter-Bold.otf brand/tools/glyphs.json` 更新字母轮廓；再运行 `python3 brand/tools/gen.py brand/products.json brand/assets`，得到标准标、字标组合、三种应用图标和小图标，浅色深色各一套。
6. **用起来**：仓库 README 头部、官网产品卡、产品站点页眉、应用内关于页，都按“展示形式”一章。
7. **更新本规范**：把新壳加进 README 的产品一览和颜色 token。

## 检查清单

- [ ] 产品名是 `<名称> Shell`，名称首字母大写或缩写全大写，名称里没有 X 和 App
- [ ] 左壳是 `ink`，右壳是一种纯色
- [ ] 两壳中间没有任何符号，没有渐变
- [ ] 产品色在 `paper` 上至少 3:1，深色值在深底上也清楚
- [ ] README、官网卡片、站点页眉都已换上新资源
