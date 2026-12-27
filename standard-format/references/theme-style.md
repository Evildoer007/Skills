# 统一主题规范

本文件维护必须执行的字体角色与颜色映射。未指定例外时，默认映射就是适用标准，不是可自由替换的建议。用户已确认的要求优先；HTML屏幕分支、Office分支和PDF源文件可以采用下文明确的不同字体与映射。局部排版不自动换主题，主题切换也不改变数据、图表类型或研究结论。

## 字体按输出格式选择

- Word与原生文档PDF：中文标题和正文默认宋体，英文与数字正文默认Times New Roman；图表英文和数字采用Arial。公式采用目标格式原生数学排版。
- Excel的标题、中文、表头和图表使用Hiragino Sans GB，数值列和英文字段代码使用Arial。原生PowerPoint的标题、正文、数字、表格和图表统一使用Hiragino Sans GB。字号见[Excel规范](excel-report.md)和[PowerPoint规范](ppt-report.md)。
- HTML及其导出PDF按下文屏幕分支和源文件排版，不强行改成宋体。不存在覆盖所有格式的单一字体白名单。
- 用户指定其他字体时按授权范围处理；字体缺失要说明实际回退，不宣称使用了尚未安装或嵌入的字体。

### HTML屏幕例外

HTML正文、标题和表格采用无衬线栈。滚动报告与固定画布演示稿按各自角色设置字号和数字字体，导出PDF时随源文件继承。

- HTML英文和数字随对应模板的字体角色设置；当前滚动报告统一苹方优先，PPT式HTML的数字表格与坐标刻度采用Arial优先。
- 当前滚动式HTML科研模板的标题、正文、目录、图题和表格统一采用 `"PingFang SC","Microsoft YaHei",Arial,sans-serif`，苹方优先。数字单元格与估计值沿用同一字体，启用等宽数字特性。正文15px、行高1.72；主标题36px、行高1.25、字距−0.025em；表格14px、行高1.5。不使用衬线正文或公网字体，黑色设置保持原样。
- PPT式HTML演示模板采用 `"PingFang SC","Microsoft YaHei",Arial,sans-serif`，苹方优先以统一中英文混排。数字表格和坐标刻度采用Arial优先。固定1600×900画布的正文以24px为基准，页标题36px、行高1.25、字距−0.02em；不引入衬线标题或公网字体。
- HTML公式块 `.eq`：`"Cambria Math","STIX Two Math","TimesNewRoman","Times New Roman","Source Han Serif SC",serif`，数学排版惯例，不随正文改动。

## HTML科研报告当前映射

当前滚动HTML和PPT式HTML采用砖红与深蓝灰，辅助蓝灰和中性灰，默认不切换为后文备选方案。不恢复粉色背景或红绿蓝组合。Excel与原生PowerPoint共用这套研究报告配色，具体用法见下文的原生模板配色说明。Word沿用朱墨，PDF继承源文件。

每种HTML模板的CSS颜色统一在其单文件style区:root中维护，JS从CSS读取。滚动报告与PPT式HTML演示稿沿用同一套红蓝映射。同一对象全报告保持相同颜色，涨跌方向使用UP_TONE与DOWN_TONE。

| token | 当前HTML的HEX |
|---|---|
| SURFACE_SUBTLE | #F5F5F5 |
| LAYOUT_RULE | #DEDEDE |
| CALLOUT_BG | #F5F5F5 |
| TABLE_HEAD_BG | #F5F5F5 |
| TABLE_ROW_LINE | #DEDEDE |
| RESULT_POS_BG | #F5F5F5 |
| RESULT_NEG_BG | #F5F5F5 |
| HEADING_INK | #000000 |
| SECTION_BADGE | #E8E8E8 |
| SECTION_NUMBER | #914339 |
| TITLE_PANEL | #F5F5F5 |
| NAV_BG | #141414 |
| NAV_ACTIVE | #303031 |
| NAV_MUTED | #C3C3C1 |
| HEATMAP_MID | #91A6B8 |
| SERIES_MAIN | #914339 |
| SERIES_MAIN_DEEP | #70332C |
| SERIES_ACCENT | #7E94A8 |
| SERIES_BENCH | #2E4A65 |
| SERIES_RISK | #78584F |
| INK | #28343E |
| PAPER | #FFFFFF |
| PANEL | #FFFFFF |
| GRID_LINE | #DEE5EC |
| GRID_LINE_STRONG | #B8C5D0 |
| TEXT_SECONDARY | #4C5B68 |
| MUTED | #75818D |
| SERIES_DEFENSE | #698197 |
| SERIES_NEUTRAL | #B8C5D0 |
| SERIES_BENCH_DEEP | #223B52 |
| SERIES_ACCENT_DEEP | #5B748B |
| NOTE_BG | #F3F6F8 |
| ROW_HOVER | #F5F7F9 |
| INPUT_FILL | #F3F6F8 |
| CALC_FILL | #F3F6F8 |
| WARNING_FILL | #F3F6F8 |
| MISSING_GREY | #A6A6A6 |
| FORMULA_BG | #F5F5F5 |
| HEATMAP_NEG | #E7EDF3 |
| HEATMAP_POS | #2E4A65 |
| RULE_BLACK | #000000 |
| UP_TONE | #914339 |
| DOWN_TONE | #2E4A65 |
| FOCUS | #2E4A65 |

滚动报告中CALLOUT_BG、TABLE_HEAD_BG、TITLE_PANEL、FORMULA_BG与RESULT_POS_BG、RESULT_NEG_BG引用SURFACE_SUBTLE，SECTION_NUMBER引用SERIES_MAIN。PPT式HTML使用既有SURFACE、RULE、INK等同义变量，INK为纯黑。语义对应即可，不为统一变量名重写模板。

图表尺寸、留白和目录宽度也在该CSS文件中集中定义。表格主线始终使用RULE_BLACK。当前HTML的页首、提示框、公式、表头与重点收益单元格共用SURFACE_SUBTLE中性浅灰底；章节编号和侧线统一使用SERIES_MAIN砖红。文本表允许细行分隔，少量收益单元格通过红蓝文字区分；不使用图表序列色填充整行。其他格式保持原表头规则。其他主题仅在用户明确要求时切换。

## Excel与原生PowerPoint的研究报告配色

两种原生模板默认沿用上表的颜色值。按下表把颜色应用到工作表、母版和可编辑对象。HTML的字体、尺寸和交互方式只适用于网页。

| 元素 | 颜色角色与使用位置 |
|---|---|
| 页面与文字 | 白底PANEL #FFFFFF，标题和表头用HEADING_INK #000000，正文用INK #28343E，说明和页脚用TEXT_SECONDARY #4C5B68 |
| 目录 | NAV_BG #141414底，白字，辅助文字用NAV_MUTED #C3C3C1。Excel当前项用NAV_ACTIVE #303031 |
| 标题与提示 | 标题面板、表头和提示条用SURFACE_SUBTLE #F5F5F5，左侧强调线用SERIES_MAIN #914339。PPTX章节号用同色文字配SECTION_BADGE #E8E8E8圆底 |
| 图表 | 策略用SERIES_MAIN #914339实线，基准用SERIES_BENCH #2E4A65虚线。并列柱按对象固定同色，单参数比较中的收益用砖红，回撤用深蓝灰 |
| 线条 | 表格三条主线用RULE_BLACK #000000，区块分隔用LAYOUT_RULE #DEDEDE，图表轴线用GRID_LINE_STRONG #B8C5D0 |
| Excel录入 | 可编辑参数和明细输入用INPUT_FILL #F3F6F8底、SERIES_BENCH #2E4A65字。一般公式沿用表格白底，重点计算结果可用SURFACE_SUBTLE浅灰底和砖红数字 |

同一策略的收益和回撤沿用同一身份色。仅在单对象按正负方向对比时使用UP_TONE与DOWN_TONE，保留正负号。表格、图表和正文中的同一指标保持一致。导出PDF时沿用源文件的颜色和显示精度。

## Word等文档的默认颜色与备选方案

所有颜色必须用token和HEX代码表达，不得只写颜色泛称。

token名称是角色标识，不是颜色名称。切换配色方案时token名称不变，只替换HEX映射。下表HEX为默认方案朱墨的取值。

| token | 角色 | 朱墨HEX |
|---|---|---:|
| SERIES_MAIN | 增强策略、核心组合、核心结论、重点箭头 | #C8102E |
| SERIES_MAIN_DEEP | Hero深色端、一级标题强调、重要边框 | #9E0B24 |
| SERIES_BENCH | 基准组合、原策略、对照项、债券资产 | #2A6FB0 |
| SERIES_BENCH_DEEP | 页眉深色端、图表深色辅助线 | #174A7C |
| SERIES_ACCENT | 章节号、样本切分、滚动训练、黄金资产 | #D99A2B |
| SERIES_ACCENT_DEEP | 流程节点强调、图表事件标记、重点标签边框 | #B07818 |
| SERIES_DEFENSE | 风险下降、防御资产 | #1F8A5B |
| SERIES_RISK | 风险因子、另类资产、异常暴露、压力情景 | #6B2E8A |
| SERIES_NEUTRAL | 现金、其他项、合并项、低优先级图例 | #B4A897 |
| UP_TONE | 正收益、正贡献、上涨 | #C8102E |
| DOWN_TONE | 负收益、亏损、下跌、回撤收窄 | #1F8A5B |
| INK | 正文主文字 | #1E1B18 |
| TEXT_SECONDARY | 段落解释、表格首列、图注正文 | #5A5148 |
| MUTED | 图注、来源、脚注、坐标轴标签 | #8C8073 |
| GRID_LINE | HTML卡片边框、图表网格线 | #EBE3D6 |
| GRID_LINE_STRONG | 章节分隔线 | #D8C9B2 |
| RULE_BLACK | 全格式三线表的顶线、表头下线、底线、分组线 | #000000 |
| FOCUS | HTML键盘焦点态描边 | #C8102E |
| PAPER | HTML页面背景、PDF浅底 | #FBF8F3 |
| PANEL | 卡片、表格、页面主面板 | #FFFFFF |
| NOTE_BG | HTML说明块浅底 | #FAF4EA |
| ROW_HOVER | HTML表格悬停底色 | #FCF8F1 |
| WARNING_FILL | 风险阈值、异常提示浅底 | #FCE4D6 |
| MISSING_GREY | 缺失值、不可得值 | #A6A6A6 |
| FORMULA_BG | HTML公式块浅底 | #FAF7F1 |
| HEATMAP_NEG | 相关性热力图负向端 | #E9F2FA |
| HEATMAP_POS | 相关性热力图正向端 | #F7DCE1 |

## 配色方案

Word等文档默认使用朱墨。Excel、原生PowerPoint和两种HTML按上文的研究报告配色执行。仅在用户明确要求切换时选用下列方案，同一份交付物保持映射一致。

| token | 朱墨 | 靛青 | 松墨 | 赭石 | 素墨 |
|---|---:|---:|---:|---:|---:|
| SERIES_MAIN | #C8102E | #1F4E79 | #1F6F54 | #B4531F | #1C1A17 |
| SERIES_MAIN_DEEP | #9E0B24 | #143A5C | #14513C | #8A3E15 | #000000 |
| SERIES_BENCH | #2A6FB0 | #C8871B | #A33B4A | #2F7B7D | #423E38 |
| SERIES_BENCH_DEEP | #174A7C | #A06A11 | #822F3B | #205859 | #2A2723 |
| SERIES_ACCENT | #D99A2B | #B0344F | #C0902B | #33518F | #696259 |
| SERIES_ACCENT_DEEP | #B07818 | #8C2740 | #9C7420 | #263E6E | #4E4842 |
| SERIES_DEFENSE | #1F8A5B | #2E8B72 | #3E7CB1 | #4E7A3C | #8E867B |
| SERIES_RISK | #6B2E8A | #7A5EA6 | #8A5A83 | #7E5A8C | #AFA9A1 |
| SERIES_NEUTRAL | #B4A897 | #A8A29B | #A8A399 | #ADA79E | #CBC8C2 |
| UP_TONE | #C8102E | #C8102E | #C8102E | #C8102E | #1C1A17 |
| DOWN_TONE | #1F8A5B | #1F8A5B | #1F8A5B | #1F8A5B | #696259 |
| FOCUS | #C8102E | #1F4E79 | #1F6F54 | #B4531F | #1C1A17 |
| INK | #1E1B18 | #16202A | #1C211D | #221A14 | #1E1B18 |
| TEXT_SECONDARY | #5A5148 | #44515E | #4C544C | #574737 | #4E4B46 |
| MUTED | #8C8073 | #7C8894 | #7E857C | #8A7967 | #86827B |
| GRID_LINE | #EBE3D6 | #E1E7ED | #E3E6DF | #EAE2D7 | #E4E1DB |
| GRID_LINE_STRONG | #D8C9B2 | #C7D0D9 | #CBD0C6 | #D6C7B3 | #CBC7C0 |
| PAPER | #FBF8F3 | #F7F9FB | #F8F8F4 | #FCF9F5 | #FFFFFF |
| PANEL | #FFFFFF | #FFFFFF | #FFFFFF | #FFFFFF | #FFFFFF |
| NOTE_BG | #FAF4EA | #F1F5F9 | #F2F4EE | #FAF3EA | #F5F4F1 |
| ROW_HOVER | #FCF8F1 | #F6F9FC | #F6F8F3 | #FCF6EF | #F8F7F5 |
| WARNING_FILL | #FCE4D6 | #FBE3D2 | #F6E6D2 | #FAE3D3 | #EDEAE5 |
| FORMULA_BG | #FAF7F1 | #F4F7FA | #F5F7F2 | #FAF6F0 | #F7F6F3 |
| HEATMAP_NEG | #E9F2FA | #E6F0F7 | #E8F1EC | #E6F1F1 | #EFEEEB |
| HEATMAP_POS | #F7DCE1 | #FBE7D6 | #F6EAD6 | #F8E2D4 | #DCD8D2 |

RULE_BLACK、MISSING_GREY及各格式规定的输入、计算和来源区底色不随备选方案变化。三线表线色任何方案下都是RULE_BLACK #000000。

### 方案定位

- 朱墨：Word等文档的默认方案。红蓝金融主题，适用于策略研究、因子分析、业绩归因等常规研究报告。
- 靛青：冷底方案。主体深蓝，对照琥珀，辅助绛红，三色互相拉开色相，适用于宏观研究、行业比较和对外正式材料。
- 松墨：低饱和方案。主体墨绿，对照绛红，辅助秋金，适用于资产配置、风险管理和长文本为主的报告。
- 赭石：暖底方案。主体陶红，对照青绿，辅助靛蓝，暖主体配冷对照，适用于路演材料和需要区别于常规研究风格的展示场景。
- 素墨：无彩方案。全部序列色为黑白灰，适用于黑白打印、送审稿和监管报送。序列必须同时用线型或标记区分，不得只靠灰阶。先核对当前实现是否已有黑白模式；没有时按下表显式设置线型、标记与填充，不假定模板存在自动开关。

素墨方案的序列区分手段固定如下，按序列顺序取用：

| 序列 | 线型 | 标记形状 | 柱状区分 |
|---|---|---|---|
| 1 | 实线 | 圆形 | 实心 |
| 2 | 长虚线 | 方形 | 描边加浅填充 |
| 3 | 点线 | 三角形 | 描边加中填充 |
| 4 | 点划线 | 菱形 | 描边加深填充 |
| 5 | 长划线 | 圆角方形 | 描边加中填充 |
| 6 | 短虚线 | 水滴形 | 描边加浅填充 |

- 素墨方案下所有折线必须显示标记点，不得用无标记折线；数据点超过14个时按间隔抽样显示，避免标记重叠成一片。

### 配色设计约束

新增方案时，以白底上的可辨认性、对象身份一致和数字可读性为准。相近蓝灰可以用于同组层次，不能机械套固定色相间隔来否定当前已确认色板。

- 多条曲线有混淆风险时叠加线型或标记，不靠增加高饱和颜色解决所有问题。
- 热力图按连续或发散语义设置色标；黑白打印应仍能通过数值或形态识别。
- UP_TONE与DOWN_TONE是方向角色，SERIES系列是身份角色。两者的HEX允许相同，但不能互相替代其数据含义。

### 涨跌语义色

- UP_TONE和DOWN_TONE与序列色分离。序列色标识对象身份，涨跌色标识数值方向，两者不得互相替代。
- 方向色首先遵循已确认的格式分支。HTML、Excel和原生PowerPoint使用砖红与深蓝灰。采用朱墨的文档使用红绿方向色。不能因市场地域判断而自动改掉用户指定颜色，国际口径只在用户要求时切换。
- 素墨方案下涨跌不用颜色区分，改用正负号、箭头符号或加粗。

### 切换方式

- HTML：CSS颜色集中在`:root`，JS通过THEME读取。滚动报告使用其现有归一化工厂，PPT式HTML使用其baseOption与axis入口，不假定两者共享同名函数。黑色文字、表格线和已确认的黑色目录不随主题美化改色。
- Word只改模板主题色板，不逐个对象改填充。
- Excel与原生PowerPoint按角色统一更新样式、母版及图表中直接指定的颜色。核查导出结果，保留表格黑色主线与深色目录。
- PDF：在源文件层切换，脚本改颜色定义块，Word PDF和HTML PDF随源文件。
- 切换后必须复查：同一对象在全报告是否仍为同一颜色，三线表是否仍为RULE_BLACK，涨跌色是否与序列色混用。

## 图表对象颜色映射

下列为对象与颜色角色的对应关系，不规定绘图顺序。不能按series先后重分配已命名对象的颜色，也不能因为图表排序改变同一对象的颜色。

1. 基准组合、原策略、对照项：SERIES_BENCH。
2. 策略组合、增强策略、核心资产：SERIES_MAIN。
3. 滚动训练、备选策略、样本切分：SERIES_ACCENT。
4. 防御资产、风险下降、回撤改善：SERIES_DEFENSE。
5. 风险因子、压力情景、另类资产：SERIES_RISK。
6. 现金、其他项、合并项：SERIES_NEUTRAL。

资产类别固定映射：

| 资产类别 | token |
|---|---|
| 权益 | SERIES_MAIN |
| 债券 | SERIES_BENCH |
| 黄金 | SERIES_ACCENT |
| 现金 | SERIES_NEUTRAL |
| 另类 | SERIES_RISK |
| 防御或低波资产 | SERIES_DEFENSE |

## 渐变和色阶

各方案的渐变端点由本方案的token推导，不另取色，不写死HEX。

- Hero渐变：`linear-gradient(120deg, SERIES_MAIN_DEEP 0%, SERIES_MAIN 55%, SERIES_ACCENT 140%)`。
- 正向单色渐变：SERIES_MAIN的10%浓度到SERIES_MAIN。
- 负向或风险改善渐变：SERIES_DEFENSE的10%浓度到SERIES_DEFENSE。
- 当前两种HTML相关矩阵使用HEATMAP_NEG、HEATMAP_MID、HEATMAP_POS连续蓝灰色阶，正负以数字为准。其他格式需要零点发散色阶时可用HEATMAP_NEG、PANEL、HEATMAP_POS，并明确中点含义。
- 敏感性收益色阶为SERIES_MAIN由浅到深三档浓度。
- 敏感性回撤色阶为SERIES_DEFENSE由浅到深三档浓度，含义为回撤越浅越深。
- 热力图不得使用彩虹色、荧光色或方案外色阶。
- 素墨方案下渐变退化为灰阶，且不得作为唯一区分手段，必须配合线型或标记。

## 线条和背景

- HTML轴标签与轴名为RULE_BLACK，保留现有细轴线。Excel与PPTX采用GRID_LINE_STRONG细轴线，线宽0.75磅，刻度文字用INK。其他静态格式可采用MUTED轴线，宽度约1px或0.75磅。
- HTML、Excel和PPTX图表默认关闭主次辅助网格及背景分区。其他静态格式需要主网格时采用GRID_LINE细线，避免喧宾夺主。
- 图表零线：TEXT_SECONDARY，实线，宽度1px或0.75磅。
- HTML卡片边框：GRID_LINE，1px。
- 全格式表格统一使用黑色三线表，线色一律RULE_BLACK #000000，不因格式改色。
- 文档与滚动HTML的表格主线按table-style.md对应单位执行；PPT式HTML保留其固定画布中的2px顶底线及1.5px表头下线，颜色始终RULE_BLACK。
- 表格不画竖线。数值和回归表正文以三线结构为主；HTML文本表与演示表可用中性细行线。Panel分组线按内容设置，不套固定条数。
- Word默认表头无底色。Excel、PPTX和两种HTML使用中性浅灰表头，导出PDF时随源文件。滚动表头还须遮挡下方内容，不能把HTML表头改成仅有透明或白色的特殊情况。
- 原生PowerPoint页脚分隔线用LAYOUT_RULE，线宽0.75磅。

## 数字格式

以下是新稿的显示精度，不能用来覆盖底层数值或改写研究定义。局部排版保留原精度，用户指定的字段精度优先；选定格式的明确规定覆盖此处共用默认。

- Excel与原生PowerPoint的收益率、波动率、回撤、权重和贡献率以百分比显示并默认保留2位小数，百分点差值保留2位小数并标明单位。坐标刻度根据间隔减少小数位。Word及文档型PDF默认显示1位百分比。HTML沿用所选图表与表格的字段精度。底层数据保留实际源精度。
- 净值通常保留3位小数，指数点位保留2位。Excel和PPTX净值对照表按各自模板区分普通净值和精细比较，列内精度统一。
- 夏普、卡玛和相关系数默认2位小数；胜率与换手先按实际定义确定是比例、次数还是成交口径，再使用对应单位和显示精度，不统一当成无单位数字。
- 回归系数、因子暴露：3位小数。
- 金额：千分位，2位小数。
- 日期：YYYY-MM-DD。
- 缺失值写NA，不适用写不适用，零值写0。
