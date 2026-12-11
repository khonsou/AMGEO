# 第三层 · Angry Miao 品牌上下文

生成 Angry Miao 检查项时，按编号引用适用的品牌资料。定位决定选题，受众画像用于提出问题，产品与交易主张各自需要对应的来源。以下日期指原资料或采集日期。

<a id="b01"></a>
## B01 · 品牌定位与两条产品线

Angry Miao（怒喵、怒喵科技）以「Future Art Community / 未来艺术社区」描述品牌。用户于 2026-11-01 指定两条核心产品线：**电竞鼠标 AM Infinity Mouse** 和 **AI device，以 CYBERBOARD R6 为例**。机械键盘属于产品形态与品牌历史。用户指定的营销参考库保留旧定位，其中的 `methodology.md` 用于理解本品牌的营销想法。五份参考原文和版本都可追溯。[当前品牌配置](../../config/brand-context.json) · [营销资料来源与版本](../brand-context/source-manifest.json)

<a id="b02"></a>
## B02 · 受众与决策阶段

三类受众来自品牌策划。沿着「发现 → 理解与比较 → 购买或参与 → 使用」选择要研究的问题；年龄、人数占比和搜索量仍需观测。独立 GEO 回答测试只提供本次用户问题。 [受众原文](../brand-context/sources/audience.md) · [中英探索问题与决策阶段](../brand-context/revision-2026-11-01/02-intent-matrix.md)

| 受众假设 | 具体问题示例 | 阶段 |
| --- | --- | --- |
| 编程极客，看重技术体验 | 我常用语音输入，怎样确认这台桌面设备能控制哪些应用？ | 理解与比较 |
| 审美收藏家，关注工艺和实物 | 镂空鼠标哪里接触手掌？有没有能看清这些位置的实物图？ | 理解与比较 |
| 潮流尝鲜者，关注发售与参与 | 我所在地区这一批次怎么购买，交付条件是什么？ | 购买前 |

<a id="b03"></a>
## B03 · 市场与发现渠道

中文以中国大陆（`zh-CN`）为范围，渠道包括中文搜索、AI 问答、装备前线和 B 站。英文以美国（`en-US`）为初始范围，渠道包括英文搜索、AI 问答、独立评测、YouTube、Reddit、X 与公开 Discord 资料。渠道名单用于安排研究，实际讨论或推荐需保留帖子、作者、日期、涉及型号与利益披露。[市场配置](../../config/project.json) · [社区与创作者证据地图](../brand-context/revision-2026-11-01/04-community-evidence-map.md)

<a id="b04"></a>
## B04 · AM Infinity Mouse 与 .97 的型号事实

原版与 .97 分属不同型号，各有产品页。2026-10-29 采集的 .97 英文商城页说明：使用一块电池时，备用电池可在接收器上充电（`F-SWAP-MECHANISM`）。据此可解释电池轮换；重连速度、单次续航和硬件表现各需对应证据。

同一来源的宣传段和规格段给出 **37g / 39g** 两种有线重量（`F-WIRED-WEIGHT`）。该字段保持隔离，正文、FAQ、对比表和结构化数据均省略有线重量，直至取得匹配版本、条件的权威资料或实测记录。[分型号入口](../agent-kit/entity-url-map.json) · [逐字段原文、条件与冲突](../agent-kit/product-facts.json)

<a id="b05"></a>
## B05 · CYBERBOARD R6 的名称与能力

2026-11-01 核读的官方预热页正文使用 CYBERBOARD AI，图片说明出现 R6。语音输入和受支持设备的硬件控制属于预热阶段的品牌说明。回答具体工作流问题时，功能、软件版本、支持设备和使用条件要与同一版本的说明或演示匹配。离线能力、最终兼容范围及量产交付情况在该记录中均待核实。[名称与能力证据卡](../brand-context/revision-2026-11-01/05-ai-device-clarity.md) · [官方预热页](https://store.angrymiao.com/pages/cyberboard-ai-kickstarter-coming-soon)

<a id="b06"></a>
## B06 · 站点角色、版本与交易政策

`www.angrymiao.com` 是品牌官网，`store.angrymiao.com` 有英文商城产品页。已记录的 `mall.angrymiao.com`、`m.angrymiao.com` 中文商品链接，其当前销售角色待核实。核对地区入口、跳转或语言对应关系时，先匹配实际页面、型号和购买路径。发布价格、库存、发货、保修等信息须保留适用地区、版本或批次、当期来源及核读日期。旧预售条款与国际商城政策仅限原有范围。[渠道与页面角色](../agent-kit/entity-url-map.json) · [品牌上下文中的隔离项](../../config/brand-context.json)
