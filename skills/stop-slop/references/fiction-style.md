# 小说、言情与角色扮演审稿

下文保留所选规则原文。角色扮演同时参考 [鱼八股规则](fish-style.md)，保留参与者对各自角色的控制权。另复核「叫得软」「尾音发黏」「软糯」「气音」「喉结滚动」「指节泛白」。本仓库扫描入口见 `SKILL.md`。

[上游原文许可](upstream-writing-licenses.md)

原文来源 [oh-story-claudecode · skills/story-deslop/SKILL.md](https://github.com/zenstory-ai/oh-story-claudecode/blob/305561ae8650007a51c39936c8a0fcd731111504/skills/story-deslop/SKILL.md#L13-L21)

## 执行边界

- 未限定范围时完整查表达、用笔、故事三层；用户指定词句、段落或某类问题时只查指定范围。
- 可直接修表达、恢复已有承接、删无功能冗余或调详略，但须保护伏笔、因果、人物选择、情绪体验与揭露顺序。改变事件、动机、结果或新增成立条件，须先出设计提案获授权；不靠加微动作、没用的材质穿搭和空镜摆设或硬造冲突制造「真人感」。
- 文风裁决只管表达，不改事实与信息边界。准确直写情绪、角色算账判断、带立场叙述与功能性停顿均可保留，不机械套「只展示不说明」、固定句长或删减率。
- 只要求检测时只出诊断、不改正文；说「去AI味」「这篇太AI了」按改稿处理（表达与用笔直接改，故事层缺口给选项待授权）。作者报告用白话、原文位置与读感后果，不写检测类别名或脚本字段。
- 长篇项目（有 `正文/` 与 `追踪/`）涉及核心事件、结局或关系走向修改时，即使已授权也带诊断转 `/story-long-write`「修改第X章」以同步追踪；仅修表达、用笔或不改结局的局部细节与事实自洽补洞且获授权时可直接改，有追踪字段变动再补提交。
- 接收外部报告或 `/story-review` 结论时，只提取可定位到正文的问题。只复用调用方已有的作者偏好，独立调用不查不记作者记忆。

原文来源 [oh-story-claudecode · skills/story-deslop/references/deslop-guide.md](https://github.com/zenstory-ai/oh-story-claudecode/blob/305561ae8650007a51c39936c8a0fcd731111504/skills/story-deslop/references/deslop-guide.md#L5-L77)

核心原则：**保留竖屏节奏、直白情绪与爽虐张力，只清真 AI 腔（公文推导、翻译腔、套词比喻堆砌、空泛说教、同义复述与因果断层）**，不求严肃文学或合长句。

## 一、表达层：保竖屏节奏，清真 AI 腔

1. **竖屏短段 vs 碎短句**：短对话快推，纯叙述保留自然口语盘算，**长篇用 1–3 句自然段与短句/对白错落呼吸，禁一行一句的均匀碎短句、纯动作碎句、连刷因果说明句、旁白人设标签及每回合旁白总结句**。
2. **用词与句式按语境判**：词表（[banned-words.md](https://github.com/zenstory-ai/oh-story-claudecode/blob/305561ae8650007a51c39936c8a0fcd731111504/skills/story-deslop/references/banned-words.md)）仅作线索，不逐词照删。
   - **优先改写（Tier 1 真 AI 腔）**：无靶子「不是 A，而是 B」及**句号/跨行三段式否定**（`不是A。/ 不是B。/ 是C。`）；「没有 X，没有 Y，只有 Z」；公文推导与**台词 PPT 名词串烧**；空洞语气标签、滥加引号、抽象大词、模板比喻及**正文 `**` 粗体**。
   - **语境保留**：有明确纠错对象的对比、递进排比、角色口语/术语、直写情绪与利害算账。
3. **只留关键道具、砍环境摆设与女频去油**：只留能改局、露破绽、割伤人的**关键道具/证物**；**无功能材质定语、熨帖穿搭、环境空镜摆设及纯标情绪的微动作一律删**，但**严禁误砍能立住活人烟火、生活苦处或搭档反差的具体细节**；砍**全知路人点名册**，留 1 器物后果 + 1 利害者失态；**女频去油**：删壁咚、物化称呼与油腻氛围词（词例见词表），改尊重边界与体面认错。
4. **说话语气与叙述视角**：对白按身份与意图区分；直球摊牌、狠话与吐槽保留，删脱离视角的解说；短篇审判与剧透按 `short-deslop.md` 留。

## 二、用笔层：篇幅落在爽点、交锋与关键变化上

通读一场戏，先定它要让读者体验什么（打脸、反制、升温、立钩、破局或关系翻转），再按重心调详略：

| 问题 | 看什么 | 怎么处理 |
|---|---|---|
| 过场水戏占篇幅 | 赶路、寒暄、美妆穿搭清单、开篇跳戏前言（脑子寄存处/境界表）与人物履历墙占开篇篇幅 | 删前言与目录流水账，压成 1–2 句直落当下危机 |
| 关键交锋被概述 | 中段数百字无对白总结报告、干巴巴罗列画面的流水账、上帝视角读心、换场复述刚演对话，或短篇导语原句重演 | 拆回现场交锋与具体物证；导语后直接接不可逆动作，禁原句重演 |
| 情绪原地打转 | 连续复述同一情绪或大段原地心理辩证 | 删心理剖析与复述，把筹码数字拍上桌，用一句掀桌台词或改局动作推进 |
| 只见结果与空洞过场 | 态度突兀翻转、天降降神解围，或**反派降智送人头/零阻力走过场** | 补真实私心反咬、意外阻滞或前文筹码；缺依据转故事层提方案 |

**网文前后对照**：
- **断句否定+粗体**：❌ `**第二声异响。**座钟停了。不是没电。是底层协议重绘。` → ✅ `挂钟停在两点一刻。方敬凑近油灯：“老钱别碰门栓，有人拿钟摆压气口。”`
- **多人点名册**：❌ `赵大牛掉水囊，孙二狗摘帽，钱三娘发白，李四海渗冷汗。` → ✅ `剑气削过，铜香炉无声滑成两半。押韩越必败的宋师叔瓜子撒了一领口：“他真是筑基初期？”`
- **心理说明书→掀桌**：❌ `唐棠张嘴想说六年付出，委屈像落叶压心头。` → ✅ `我拿笔在协议签名栏画叉塞回他兜里：“结清上月四十二万，明早十点搬家。”`
- **PPT 台词+复述**：❌ `“把评估培训风控落地。”（换场原样复述两百万工期）` → ✅ `他圈出报价单：“德国阀换国产。”出门发老魏：“两百万四十天，敢赌翻新吗？”`
- **动作碎句+环境摆设**：❌ `门开了。/ 不是三叔。/ 他端骨瓷杯，秋风掠过玻璃幕墙。` → ✅ `三婶挤进院攥着借条笑：“差八万彩礼先垫上。”罗成亮手机：“去年借我爸三万还差两万八呢。”`
- **女频油腻→克制苏感**：❌ `祝衡眸色一暗，喉结轻滚低哑道：“小女人还想跑？”空气发烫。` → ✅ `雨檐下祝衡递干毛巾：“上车，顺路。”舒禾拆台：“上周不是说别太熟？”他避开视线轻声认错：“那句不算。”`

## 三、故事层与改稿权限

沿事件核对行为依据、因果承接、人物立场、解法支撑、场后变化与知情顺序。**短篇常见桥段（偷听、自爆、围观打脸、明确触发后快速决裂）与长篇金手指爽点属题材约定，不按刑侦或现实主义判假。**

| 普通去味直接落改 | 须作者授权（未授权只列最小方案） |
|---|---|
| 修表达、删水戏复述、恢复已有前情承接 | 新增动机、证据、身份、能力或事件 |
| 展开已定交锋与反馈、修指代/时序笔误 | 改人物决定、胜负、关系走向、揭露时机或结局 |

审稿只报不改；改后回读核对事实承接与字数下限，不凑字不砍穿。

## 按检测类别或问题限定范围

未限范围三层全检；指定类别只修该范围（范围外设计缺口单列提示）：

| 问题名 | 检查重点 |
|---|---|
| 套词、句式 | Tier 1 句式与套词判断 |
| 情绪 | 去复述 + 直写与删除测试 |
| 节奏 | 压过场、展交锋 + 短段 |
| 对话 | 筹码交锋 + 说话语气差异 |
| 收尾 | 兑现/卡点 + 去空泛总结 |
| 解释与安排感 | 删推导腔 + 因果知情边界 |

## 脚本提示怎样进入语义判断

脚本仅作线索，`advisory` 非硬门槛；`review_required` 优先改写，确有功能可留或登 `.deslop-whitelist`（加粗项高频 `review_required`，短篇按 `short-deslop.md`）：

| 脚本提示类别 | 语义判断重点 |
|---|---|
| **`not-is-comparison`**、**`reverse-not-is`**、**`negation-parade`**、`negation-pair-tic` | 无靶子否定铺垫；明确纠错/辩解可留 |
| **`voice-contrast`** | 「声音不大…却」；删铺垫写台词分量 |
| **`em-dash`**、`ellipsis-density-tic`、`exclamation-density-tic` | `——` 过密改标点；禁省略号刷屏；`！` 只留给情绪高潮 |
| **`trailer-ending`**、**`trailer-summary`** | 删命运/注定/鸡汤升华；短篇信息差预告留 |
| `formulaic-parallelism`、`quote-emphasis-tic` | 工整栏目与滥加引号是否机械 |
| `cliche-density-tic`、`metaphor-density-tic`、`dramatic-cliche-tic`、`romance-cliche-tic` | 套词/比喻/戏剧/女频油腻词（豁免 `轻笑/低笑`）扎堆 |
| `stock-reaction-tic`、`micro-action-tic`、`action-list-tic`、`short-plastic-reaction-tic`、`idle-prop-decoration-tic` | 微动作、敷衍模板反应与没用的材质穿搭光影摆设只装饰不改局就删 |
| `period-stutter`、`overcompressed-prose-tic`、`low-connective-density-tic`、`staccato-paragraph-tic` | 缺口语因果/抽干内心写成纯动作碎句才改；正常短段不合 |
| `long-paragraph` | 过长按镜头/对话断段 |
| `abstract-summary-tic`、`reasoning-chain-tic` | 删推导盖章，留利害算账 |
| `system-notice-formality-tic` | 系统提示语气是否贴合设定 |

零命中不代表无问题；改后回读验爽感流畅。

原文来源 [oh-story-claudecode · skills/story-deslop/references/banned-words.md](https://github.com/zenstory-ai/oh-story-claudecode/blob/305561ae8650007a51c39936c8a0fcd731111504/skills/story-deslop/references/banned-words.md#L1-L29)

# AI 味词句信号索引（分级版）

> 谁读：去味、审稿、改写时查信号用；表达服从作者要求、本书文风及短篇 `short-deslop.md` 覆盖，不逐词照删，不以清零为目标。

## Tier 1：真·AI 公文 / 翻译 / 抽象总结腔（优先改写）

以下形态在正常网文叙述中信息密度低、机器味重，命中后优先回到具体动作、对话、筹码或角色直白算账：

| 类别 | 典型形式 | 判断与改法 |
|---|---|---|
| 无靶子否定翻转 | 不是 A，（而）是 B；**句号/跨行 `不是A。/ 不是B。/ 是C。`**；没有 X，没有 Y，只有 Z；伪精确感官对比与心理临床拆解 | 无人误解 A 时直写 B；正当纠错可留 |
| 万能状语与人设标签 | 带着一丝不易察觉；声音不大却不容置疑；旁白直贴人设标签或替读者划重点 | 删旁白贴标签与划重点，靠台词与行动演 |
| 公文与推导链 | 这意味着；真正重要的是；由此可见；综上所述；**台词 PPT 串烧（第一/二/三+评估/风控）** | 删报告与 PPT 腔（❌`典型的习得性无助` → ✅`连骂的力气都没了，只觉得这五年像笑话`），留口语算账 |
| 抽象收束与大词 | 命运的齿轮；这一夜注定无人入眠；新的人生刚刚开始；**鸡汤作文尾（这就是X的意义/花了N年才明白/光芒万丈/余生皆坦途）** | 删作者盖章与读后感升华，收在最后一个具体动作、台词或后果上 |
| 模板比喻与虚饰 | 如潮水般涌来；**女频油腻/爹味套词（指节泛白、宠溺、眸色一暗、喉结轻滚、声音低哑、耳尖泛红、骨节分明大手、空气发烫、小女人、小白兔、女人你）**；静得掉针可闻；无功能材质与空镜摆设（骨瓷/紫檀/黄铜/磨砂/咖啡机嗡鸣/淅淅沥沥） | 删空比喻、油腻标签与空镜摆设，换具体画面、边界尊重或改局物件 |
| 滥用引号强调 | 给普通名词反复加引号（「机会」「答案」「蜕变」） | 无反讽或引用意图就去引号直写 |
| 机械工整与提纲 | 至于 X 不 X；连串三五字极碎电报段或连三段同主语排比（`她说我…`）；流水账动作链 | 恢复自然主干与长短呼吸；正常竖屏短段不据此合长句 |
| 高频 AI 套名与跳戏前言 | 开篇跳戏前言（大脑寄存处/求好评/境界表）；高频套名（陆砚深/周砚深/周砚礼/沈砚/林砚/林知微/温知微/林晚/林婉清/苏婉清/苏晚晴/顾沉舟/陆沉舟/周明远/陈默/苏晚） | 删开篇跳戏前言；起名避开高频套名扎堆（作者指定除外） |

## Tier 2：网文通用短语（单用合法，仅连刷扎堆或脱离语境才改）

以下词句在真人爆款中高频出现，**单用偶发贴合现场不判错**；仅同场成串刷屏或代替交锋时压缩：

| 类别 | 常见短语 | 保留边界 |
|---|---|---|
| 情绪与反应短语 | 脸色一变、心口一沉、眼皮一跳、背脊一凉、倒吸冷气、心里咯噔、呼吸一滞、半寸/手停半空/绷紧/唇角极淡弧度；**`轻笑/低笑`禁误杀** | 贴合节拍偶用可留；禁危机成串刷生理模板或跨章复读同一尺度/微动作 |
| 程度与口语过渡 | 微微、淡淡、缓缓、轻轻、突然、瞬间、猛地、仿佛、好家伙、偏偏、因为/毕竟/所以 | 承担节奏可留；禁连刷「因为/毕竟/所以」说明文解释句或 `好家伙/瞬间` 刷屏 |
| 短篇与爽文叙事 | 他/她不知道的是、殊不知、没人知道、演得真好、谁都看得出他在撒谎、所有人都震惊了 | 短篇信息差预告（限导语或关键转折偶用，勿每节刷屏）、第一人称审判与分层围观按 `short-deslop.md` 保留；禁空预告与千人一腔假震惊 |
| 情绪直写与心理 | 他感到愤怒、她终于明白、心中暗道、心里某个地方软了 | 承接判断、转折或下步行动时可留；上下文已演足且无新信息才删 |

原文来源 [oh-story-claudecode · skills/story-deslop/references/short-deslop.md](https://github.com/zenstory-ai/oh-story-claudecode/blob/305561ae8650007a51c39936c8a0fcd731111504/skills/story-deslop/references/short-deslop.md#L1-L20)

# 短篇卖点保护与规则覆盖

> 谁读：去味、审稿或写手处理短篇（单个 `正文.md`）必读，优先于 `deslop-guide.md` 与 `banned-words.md` 默认值。

网络短篇是竖屏强情绪快节奏产品。只清真 AI 腔（翻译腔、套词堆砌、空泛说教、车轱辘复述、工程词与截断），不改成慢热严肃文学。

## 规则覆盖表

| 通用规则 | 短篇覆盖（必须保留，不据此判错或改写） | 只在这些情况才改 |
|---|---|---|
| `deslop-guide.md` 表达层（竖屏短段与接顺残句） | 保留竖屏短段（对白独行、吐槽与爆点切快）及对话内 `——`；**旁白 `——` 极少用** | 连续动作强拆成连发纯动作碎行、缺主语/因果断裂，或旁白 `——` 刷屏 |
| `deslop-guide.md` 用笔层（保留慢处、环境质感） | 保留 150–300 字开门见山导语、开头迅速入冲突、高对话推冲突（吐槽/悬疑可偏内心独白）与快进节奏 | 换场水戏、**没用的材质穿搭环境摆设与油腻氛围词**、**长段说教演讲腔**（长段说教拆成短句对质） |
| `deslop-guide.md` 故事层（严苛取证、独立动机） | 保留偷听撞破、围观打脸、明确触发后快速心死等短篇常见桥段；除悬疑外不抠刑侦取证 | 事实矛盾、时代词穿帮（如古风混现代用语）、反派无脑送头走过场或强洗白 |
| `banned-words.md`（反应词、预告、盖章） | 保留直写情绪、常见反应短语、第一人称审判与克制剧透（通常只放导语末）、明账清算 | 空泛大词、**鸡汤尾与电影旁白抒情尾**（改具体动作或开篇原物呼应） |

- **短篇对照**：❌ `我在茶水间听掌柜冷笑。这就是离开的意义，崭新人生才开始。` → ✅ `我蹲水井边听钱掌柜冷笑。腊月封条贴上钱记，我合账：“暗账早烧了，开春老铺我三成收。”`

## 改稿与审稿边界

最小处理：压空泛重复，不把直白情绪改晦涩。改决定、新动机/证据或改结局须作者授权；事实以 `设定.md`、`小节大纲.md` 与正文为准。

原文来源 [dsh-whale-writing · README.md](https://github.com/Azonda/dsh-whale-writing/blob/9c373ddffb4a4febaf634fbcc31868cdd00baf8b/README.md#L62-L86)

## 档位速查

风格管「怎么说」，严谨管「说到什么程度算数」。两档正交，可自由组合；注入时严谨在前、风格在后。

**风格**

| 档位 | 定位 | 一句话 |
|---|---|---|
| T1 鲸定谔 | 严肃工程写作 | 术语精确，先定义后展开，删掉一切装饰 |
| T2 海明鲸 | 简明扼要 | 短句，一段一个意思，不堆副词 |
| T3 奥格鲸 | 广告营销 | 标题即利益点，用第二人称，结尾给行动 |
| T4 鲸尔德 | 辞藻华丽考究 | 允许警句与通感，但每处修辞都要服务意思 |
| 自动 | — | 模型判断任务类型后直接写档 |

**严谨**

| 档位 | 定位 | 一句话 |
|---|---|---|
| L1 史官 | 绝对严肃公正 | 每个论断都有出处，没有就不写 |
| L2 辩护律师 | 论文 / 论证 | 结论先行，优势排开，局限框定 |
| L3 科普作家 | 通俗准确 | 允许类比和简化，关键数字不能错 |
| L4 说书人 | 文案场景 | 选择性真实，可修辞夸张，不编可证伪的数字 |
| L5 小说家 | 虚构创作 | 不限事实，只要求内部自洽 |
| 自动 | — | 模型判断后直接写档 |

原文来源 [awesome-novel-skills · README.md](https://github.com/UnderleveledBuilder/awesome-novel-skills/blob/0120c2481444bb14f0c578453371e3980c40ac8b/README.md#L670-L1217)

### 去 AI 味 · 润色

让文字读起来不像 AI 写的。不限于小说，网文作者用得最多。

- 🌟 **[Humanizer-zh](https://github.com/op7418/Humanizer-zh)** · ★ 24.5k<br>blader/humanizer 的中文改编版：按 31 个检查点（含 6 项中文专项）清理空话和模板句，保留事实、确定程度与作者语气<br><sub>阶段：审稿</sub><br><sub>更新于 2026-09-23 · 中文 · MIT</sub><br><sub>💡 通用中文润色，不专门针对小说；规则源自 blader/humanizer，已按中文重写</sub>

- 🌟 **[lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone)** · ★ 9.7k<br>用 283 万字人机对照语料检验 26 项「AI 味」特征，只按通过检验的 11 项改写，附可复算的检测脚本<br><sub>阶段：审稿</sub><br><sub>更新于 2026-11-11 · 中文</sub><br><sub>💡 通用中文，非小说专用</sub>

- 🌟 **[shuorenhua](https://github.com/MrGeDiao/shuorenhua)** · ★ 2.9k<br>中文优先的去套话改写：保留数字、条件、承诺和作者口气，可选自由/句内/原位三档改动范围，附 123 条评测集<br><sub>阶段：审稿</sub><br><sub>更新于 2026-12-06 · 中文 · MIT</sub><br><sub>💡 主要面向说明文、工作文本和个人文章，不专门针对小说</sub>

- **[humanizer](https://github.com/blader/humanizer)** · ★ 77.7k<br>按维基百科「Signs of AI writing」清单去除 AI 写作痕迹<br><sub>阶段：审稿</sub><br><sub>更新于 2026-11-19 · 英文 · MIT</sub>

- **[stop-slop](https://github.com/hardikpandya/stop-slop)** · ★ 19.5k<br>识别并删掉 AI 套话、模板句式和节奏问题<br><sub>阶段：审稿</sub><br><sub>更新于 2026-03-17 💤 · 英文 · MIT</sub>

- **[human-writing](https://github.com/KKKKhazix/human-writing)** · ★ 4.9k<br>活人感写作：让 AI 写的中文像具体的人在说话，适用小说、公众号、口播等<br><sub>阶段：审稿</sub><br><sub>更新于 2026-11-15 · 中文 · MIT</sub>

- **[sepia](https://github.com/Nanako0129/sepia)** · ★ 4k<br>面向小说的去 AI 味：修复叙事结构，按场合匹配文风规则，方法来自 StoryScope 论文<br><sub>阶段：审稿</sub><br><sub>更新于 2026-12-05 · 英文 · 6 个 skill · MIT</sub>

- **[speak-human-tw](https://github.com/Raymondhou0917/speak-human-tw)** · ★ 1.2k<br>繁体中文去 AI 味：抓 35+ 种 AI 写作痕迹，同时把大陆用语和半角标点改成台湾写法，附交稿前自评检核表<br><sub>阶段：审稿</sub><br><sub>更新于 2026-12-06 · 中文 · MIT</sub><br><sub>💡 面向文案、电子报和办公文字，会把大陆用语改成台湾用语，简体网文别用</sub>

- **[De-AI-Prompt-Enhancer-Writer-Booster-SKILL](https://github.com/OUBIGFA/De-AI-Prompt-Enhancer-Writer-Booster-SKILL)** · ★ 1k<br>中文去 AI 味 + 作者文风复现两套 skill，小说文本会先过叙事层十项检查（主题被说破、情绪只靠身体反应等）<br><sub>阶段：审稿</sub><br><sub>更新于 2026-09-17 · 中文 · 7 个 skill</sub><br><sub>💡 README 自述在 op7418/Humanizer-zh 基础上升级，叙事层和文风模块是新增内容</sub>

- **[qu-ai-wei](https://github.com/LifelongLazyLearner/qu-ai-wei)** · ★ 865<br>简体中文去 AI 味：清理套话、翻译腔和机械排比，保留事实、正式程度和原文声口，没有问题的真人文字不改<br><sub>阶段：审稿</sub><br><sub>更新于 2026-11-30 · 中文 · MIT</sub><br><sub>💡 通用中文，不专门针对小说</sub>

- **[humanizer-zh-next](https://github.com/Hyacehila/humanizer-zh-next)** · ★ 269<br>中文润色去 AI 味：35 类模式各配中文示例和适用边界，按需加载商务营销、学术写作、基金申请三个专用分支<br><sub>阶段：审稿</sub><br><sub>更新于 2026-10-25 · 中文 · MIT</sub><br><sub>💡 基于 op7418/Humanizer-zh 与 blader/humanizer，另加商务/学术/基金三个分支、文件保护规则和结构检查脚本</sub>

- **[humanize-text-skill](https://github.com/lynote-ai/humanize-text-skill)** · ★ 242<br>中英双语去 AI 味：规则检测器识别 50 类问题并打分，改写时保护数字、命令和引文，再向口语/专业/技术语气靠拢<br><sub>阶段：审稿</sub><br><sub>更新于 2026-11-30 · 多语言 · 2 个 skill · MIT</sub><br><sub>💡 文档以英文为主；检测器是零依赖的 Node.js 脚本；场景偏 README、发布说明、状态更新等技术文本</sub>

- **[anti-vibe-writing](https://github.com/weijt606/anti-vibe-writing)** · ★ 138<br>中英双语去 AI 味终稿：删模板句、咨询腔、过度 Markdown、破折号和模型复制残留（oaicite 等），可选贴近指定作者文风<br><sub>阶段：审稿</sub><br><sub>更新于 2026-12-06 · 多语言 · MIT</sub><br><sub>💡 通用润色，不专门针对小说</sub>

- **[zh-humanizer-literary](https://github.com/mengke-wang/zh-humanizer-literary)** · ★ 90<br>中文去 AI 味与文采增强：删套话，把抽象判断换成具体的人、场景和动作，在准确前提下补命名、意象和节奏<br><sub>阶段：审稿</sub><br><sub>更新于 2026-08-07 · 中文 · MIT</sub><br><sub>💡 风格提炼自作者王梦珂（好事发生 App）的公开写作，示例多为公众号、小红书和产品文案</sub>

- **[qu-ai-wei](https://github.com/baibanbao/qu-ai-wei)** · ★ 75<br>中文去 AI 味：合并王佩写作系统、humanizer-zh、lieflat 三家规则并裁决七处冲突，分自家稿、白名单两种改稿模式<br><sub>阶段：审稿</sub><br><sub>更新于 2026-09-23 · 中文 · MIT</sub><br><sub>💡 面向一般中文稿件，不是专为小说写的</sub>

- **[de-ai-tone](https://github.com/allenloves/de-ai-tone)** · ★ 67<br>繁体中文写作与翻译的去 AI 味规范：18 条禁用/限用规则、欧化句式还原、台湾用语对照、生成后逐条自检<br><sub>阶段：审稿</sub><br><sub>更新于 2026-11-05 · 中文 · CC-BY-SA-4.0</sub><br><sub>💡 面向繁中（台湾）通用写作与翻译，不是专为小说写的；CC BY-SA 4.0</sub>

- **[tramstop-skill](https://github.com/alchaincyf/tramstop-skill)** · ★ 60<br>电车站：不靠禁词表的中文去 AI 味，按四层 AI 味模型诊断，再往文中注入作者自己的真实素材和细节，方法来自四版本盲测<br><sub>阶段：审稿</sub><br><sub>更新于 2026-12-05 · 中文 · MIT</sub><br><sub>💡 通用润色，不专门针对小说；盲测数据在 references/evidence.md</sub>

- **[novel-humanize](https://github.com/qi531416/novel-humanize)** · ★ 38<br>中文小说/网文去 AI 味：逐句细改打散骨架，对话改「」、清零破折号、调标点节奏，保剧情不 OOC，L1-L4 分层自检<br><sub>阶段：审稿</sub><br><sub>更新于 2026-08-06 · 中文</sub><br><sub>💡 融合 anti-zhuque、ultra-remove-ai、wechat-ai-detox 的规则，另引用 laoguo2025/huoren-write 与 KKKKhazix/human-writing 的细则（需到原仓库查阅）；目标之一是通过腾讯朱雀检测</sub>

- **[formosa-humanizer](https://github.com/nagameTW/formosa-humanizer)** · ★ 30<br>按台湾用语和中文标点重写的 blader/humanizer：去 AI 腔，同时找出混进来的大陆用语，保留「」引号<br><sub>阶段：审稿</sub><br><sub>更新于 2026-10-22 · 中文 · MIT</sub><br><sub>💡 通用繁中润色，不专门针对小说</sub>

- **[zu-article-polisher-skill](https://github.com/wwenj/zu-article-polisher-skill)** · ★ 20<br>中文长文去 AI 味：识别模板开场、假问题、否定式排比、强行升华、宣传腔等，重写文章骨架，附 Markdown 风格检查脚本<br><sub>阶段：审稿</sub><br><sub>更新于 2026-06-23 · 中文</sub><br><sub>💡 面向技术文章、公众号和讲稿，非小说专用</sub>

- **[chinese-grammar-proofreader](https://github.com/orange4664/chinese-grammar-proofreader)** · ★ 19<br>中文病句检查：逐句查语序、搭配、成分残缺、指代不明、两面对一面等，只做最小修改，歧义句给两种改法<br><sub>阶段：审稿</sub><br><sub>更新于 2026-10-01 · 中文 · MIT</sub><br><sub>💡 只查语病、不做去 AI 味；例句以说明文/技术文为主</sub>

- **[natural-writing-skill](https://github.com/yyx20202020/natural-writing-skill)** · ★ 19<br>中英文去 AI 味：按修改力度与结构范围两组参数改写，按写作样本校准文风，附脚本核对数字、日期、代码等事实是否丢失<br><sub>阶段：审稿</sub><br><sub>更新于 2026-07-16 · 多语言 · MIT</sub><br><sub>💡 适用场景以公众号、口播稿、技术文档等非虚构为主，非小说专用</sub>

- **[fiction-humanizer-zh](https://github.com/deedeekong07-alt/fiction-humanizer-zh)** · ★ 15<br>中文小说去 AI 味：修复梗概感、情绪标签、对白汇报腔、冲突无代价，按铺垫-过程-余波重写，强化前 300 字和章末钩子<br><sub>阶段：审稿</sub><br><sub>更新于 2026-06-01 💤 · 中文 · MIT</sub><br><sub>📚 番茄 · 七猫 · 起点</sub>

- **[sloptrim-zh](https://github.com/ismilewolf-eng/sloptrim-zh)** · ★ 15<br>中文去 AI 味：85 条模式加本地检测脚本给 0-100 分，按分数分档改写，保留事实和限定词，另有歌词模式<br><sub>阶段：审稿</sub><br><sub>更新于 2026-10-18 · 中文 · Apache-2.0</sub><br><sub>💡 通用中文去 AI 味，非小说专用；基于英文 sloptrim 汉化</sub>

- **[writing-skills.TW](https://github.com/aeopress/writing-skills.TW)** · ★ 15<br>繁体中文（台湾）去 AI 味与节奏打磨：humanizer-tw 清 AI 腔和大陆用语，good-writing-tw 调句子节奏，附英文 humanizer<br><sub>阶段：审稿</sub><br><sub>更新于 2026-12-05 · 中文 · 6 个 skill · MIT</sub><br><sub>💡 通用写作，非小说专用；作者 yelban 已把原 humanizer.TW 并入此仓库</sub>

- **[zh-tw-humanizer](https://github.com/acchuang/zh-tw-humanizer)** · ★ 15<br>繁体中文（台湾）去 AI 味：62 种 AI 写作特征、157 组两岸用语替换，--source 核对改写没编造也没漏事实，附 33 例评测<br><sub>阶段：审稿</sub><br><sub>更新于 2026-11-27 · 中文 · MIT</sub><br><sub>💡 通用繁中润色，不专门针对小说</sub>

- **[de-ai-router](https://github.com/YuliangXiu/de-ai-router)** · ★ 12<br>去 AI 味路由：按文本类型和意图从 10 个去 AI 味 skill 中选首选与备选再执行，中文文本路由到 qu-ai-wei / humanizer-zh<br><sub>阶段：审稿</sub><br><sub>更新于 2026-11-19 · 多语言 · 12 个 skill · MIT</sub><br><sub>💡 仓库打包附带 10 个他人的去 AI 味 skill（其中 2 个上游无许可证），自身只新增路由层</sub>

- **[mohen](https://github.com/cxzxx783/mohen)** · ★ 12<br>中文自媒体人味写作 skill：写前调研、标题、成稿、12 项去 AI 味硬门槛、AI 味评分和平台适配，附质检脚本与网页版单文件<br><sub>阶段：审稿</sub><br><sub>更新于 2026-10-18 · 中文</sub><br><sub>💡 面向小红书、头条、百家号、公众号文章，不针对小说；CC BY-NC-SA 4.0，不可商用；网页版单文件实际文件名是 mohen-v5.1-*.txt</sub>

- **[dsh-humanizer-zh](https://github.com/LeonRoxie/dsh-humanizer-zh)** · ★ 10<br>中文去 AI 味 DSH 插件：5 维 AI 指纹检测（句长、段落波动、连接词密度等）、15 种改写手法，分学术、商务、通用文体<br><sub>阶段：审稿</sub><br><sub>更新于 2026-11-13 · 中文 · MIT</sub><br><sub>💡 面向论文和报告降 AIGC 检测率，不专门针对小说；数字、结论、专名、引用不改。2026-11 新建</sub>

- **[huoren-write](https://github.com/laoguo2025/huoren-write)** · ★ 10<br>网文与短剧文本的去 AI 味打磨：清理模板腔、假精确、万能安抚腔和强行升华，保留剧情事实与人物声口，附检查脚本<br><sub>阶段：审稿</sub><br><sub>更新于 2026-06-25 · 中文</sub><br><sub>💡 同时覆盖短剧剧本</sub>

- **[chinese-de-ai-writing](https://github.com/tangwenwen-md/chinese-de-ai-writing)** · ★ 8<br>按证据分级的中文去 AI 味审稿与改稿：只执行语料验证过的规则，不新增事实、不改断言强度，附扫描脚本和验证结果<br><sub>阶段：审稿</sub><br><sub>更新于 2026-11-04 · 中文 · MIT</sub><br><sub>💡 规则改编自 lieflat-less-ai-tone、Humanizer-zh 等 7 个项目（见 THIRD_PARTY_NOTICES.md），另加证据分级和 HC3 语料验证；语体专项覆盖小红书、口播、科普、公文、学术，不含小说</sub>

- **[human-tone-writing](https://github.com/betterwu7889/human-tone-writing)** · ★ 8<br>人味写作三层法：先按金字塔原则写对结构，再从立场、细节、节奏上去 AI 味，最后补说服力和个人风格<br><sub>阶段：审稿</sub><br><sub>更新于 2026-09-03 · 中文 · MIT</sub><br><sub>💡 示例偏汇报、方案、公众号等非虚构文本</sub>

- **[humanize-chinese-writing](https://github.com/fy-agent/humanize-chinese-writing)** · ★ 7<br>中文去 AI 味与人性化改写：清理黑话、套话、模板腔，可按作者样本匹配风格，并检查 HTML 页面和分析稿的信息密度<br><sub>阶段：审稿</sub><br><sub>更新于 2026-08-11 · 中文</sub><br><sub>💡 面向文章、邮件、网页等非虚构文本；PolyForm Noncommercial 许可，不可商用</sub>

- **[open-writing-skill](https://github.com/realchendahuang/open-writing-skill)** · ★ 7<br>个人文风去 AI 味写作骨架：用自己的范文原文打底，长文、短动态分音色防串味，禁词清单只做兜底<br><sub>阶段：审稿</sub><br><sub>更新于 2026-11-11 ⚠️ · 中文 · MIT</sub><br><sub>💡 是要自己填范文的骨架，不放范文没效果；另有给网页聊天框用的单文件版。2026-11 新建</sub>

- **[xiaoci-skill](https://github.com/evoworkAI/xiaoci-skill)** · ★ 7<br>中文去 AI 味：23 条带密度门限的可改规则加 19 条禁改清单，按 9 种语体调门限，scan.py 计算 AI 味浓度并记改动台账<br><sub>阶段：审稿</sub><br><sub>更新于 2026-09-17 · 中文 · MIT</sub><br><sub>💡 基于 larashero3-dotcom/lieflat-less-ai-tone 的 283 万字语料数据，另加禁改清单、语体路由和扫描脚本；小说/散文语体默认最高保护，改动最少；附可粘贴进网页 AI 的 PROMPT.md</sub>

- **[novel-to-webnovel](https://github.com/aimerfeng/novel-to-webnovel)** · ★ 3<br>把日轻译稿、机翻稿的翻译腔改成中文网文口感：分三档程度，格式清理、风格定调、样例确认、分块并行改写、QA 脚本<br><sub>阶段：审稿</sub><br><sub>更新于 2026-07-03 · 中文 · MIT</sub><br><sub>💡 需要 perl。默认另存新文件；重度档会把人名和背景改成中国本土</sub>


<details><summary>安装命令</summary>

```bash
# 默认命令基于 skills CLI，未逐个验证，以各仓库 README 为准
# Humanizer-zh
npx skills add op7418/Humanizer-zh
# lieflat-less-ai-tone
npx skills add larashero3-dotcom/lieflat-less-ai-tone
# shuorenhua
npx skills add MrGeDiao/shuorenhua
# humanizer
npx skills add blader/humanizer
# stop-slop
npx skills add hardikpandya/stop-slop
# human-writing
npx skills add KKKKhazix/human-writing
# sepia
npx skills add Nanako0129/sepia
# speak-human-tw
npx skills add Raymondhou0917/speak-human-tw
# De-AI-Prompt-Enhancer-Writer-Booster-SKILL
npx skills add OUBIGFA/De-AI-Prompt-Enhancer-Writer-Booster-SKILL
# qu-ai-wei
npx skills add LifelongLazyLearner/qu-ai-wei
# humanizer-zh-next
npx skills add Hyacehila/humanizer-zh-next
# humanize-text-skill
npx skills add lynote-ai/humanize-text-skill
# anti-vibe-writing
npx skills add weijt606/anti-vibe-writing
# zh-humanizer-literary
npx skills add mengke-wang/zh-humanizer-literary
# qu-ai-wei
npx skills add baibanbao/qu-ai-wei
# de-ai-tone
npx skills add allenloves/de-ai-tone
# tramstop-skill
npx skills add alchaincyf/tramstop-skill
# novel-humanize
npx skills add qi531416/novel-humanize
# formosa-humanizer
npx skills add nagameTW/formosa-humanizer
# zu-article-polisher-skill
npx skills add wwenj/zu-article-polisher-skill
# chinese-grammar-proofreader
npx skills add orange4664/chinese-grammar-proofreader
# natural-writing-skill
npx skills add yyx20202020/natural-writing-skill
# fiction-humanizer-zh
npx skills add deedeekong07-alt/fiction-humanizer-zh
# sloptrim-zh
npx skills add ismilewolf-eng/sloptrim-zh
# writing-skills.TW
npx skills add aeopress/writing-skills.TW
# zh-tw-humanizer
npx skills add acchuang/zh-tw-humanizer
# de-ai-router
npx skills add YuliangXiu/de-ai-router
# mohen
npx skills add cxzxx783/mohen
# dsh-humanizer-zh
npx skills add LeonRoxie/dsh-humanizer-zh
# huoren-write
npx skills add laoguo2025/huoren-write
# chinese-de-ai-writing
npx skills add tangwenwen-md/chinese-de-ai-writing
# human-tone-writing
npx skills add betterwu7889/human-tone-writing
# humanize-chinese-writing
npx skills add fy-agent/humanize-chinese-writing
# open-writing-skill
npx skills add realchendahuang/open-writing-skill
# xiaoci-skill
npx skills add evoworkAI/xiaoci-skill
# novel-to-webnovel
npx skills add aimerfeng/novel-to-webnovel
```

</details>

<a id="group-craft"></a>
### 写作基本功

不限于网文的叙事理论和练习：结构、人物、对白、视角。

- **[creative-writing-skills](https://github.com/haowjy/creative-writing-skills)** · ★ 633<br>通用创意写作插件：写作/批评/修改/探索分工，含故事规划、故事记忆、读者模拟<br><sub>阶段：大纲 · 正文 · 记忆 · 审稿</sub><br><sub>更新于 2026-12-04 · 英文 · 24 个 skill · Apache-2.0</sub>

- **[agent-skills](https://github.com/jwynia/agent-skills)** · ★ 199<br>叙事技能大全：故事教练、合写、大纲、人物弧光、对白、结局、反套路、闪小说，大量世界观构建体系<br><sub>阶段：设定 · 人物 · 大纲 · 正文 · 审稿</sub><br><sub>更新于 2026-02-24 💤 · 英文 · 119 个 skill</sub><br><sub>💡 也含营销等非虚构 skill，按需挑选安装</sub>

- **[novel-writing](https://github.com/wgwtest/novel-writing)** · ★ 58<br>小说写作基本功 skill：场景/章/卷的因果规划、视角与知情边界、有后果的对话、保留作者声音的修订与审稿<br><sub>阶段：大纲 · 正文 · 审稿</sub><br><sub>更新于 2026-09-26 · 英文 · MIT</sub><br><sub>💡 skill 正文为英文，示例有中英两版</sub>

- **[writing-skills](https://github.com/Calliope-Editor/writing-skills)** · ★ 17<br>13 个只评不写的英文小说 skill：结构/行文/校对/连贯性编辑、角色卡、试读读者团、经纪人首页审读，以及对话、场景、叙述距离练习<br><sub>阶段：人物 · 审稿</sub><br><sub>更新于 2026-07-16 · 英文 · 13 个 skill · MIT</sub><br><sub>💡 由写作应用 Calliope 发布，可选接其 MCP；skill 本身不需要账号</sub>

- **[inkcraft-writing-skills](https://github.com/Fei2411/inkcraft-writing-skills)** · ★ 15<br>13 种网文体裁的写作方法库，每个体裁分结构、前三章、场景写法、成文规范、自检清单五份，带体裁自动分流 skill<br><sub>阶段：大纲 · 正文 · 审稿</sub><br><sub>更新于 2026-09-12 · 中文 · 14 个 skill</sub><br><sub>💡 CC BY 4.0；由商业产品 InkCraft 的写作材料提炼，不含软件本身</sub>

- **[wangwen-writing-skill-kit](https://github.com/hyi1233/wangwen-writing-skill-kit)** · ★ 14<br>网文方法论技能包：一个调度 skill 按需加载开篇、金手指、简介、伏笔、爽感、人物、节奏、去AI化、拆书等 13 个模块<br><sub>阶段：选题 · 人物 · 大纲 · 正文 · 审稿 · 包装</sub><br><sub>更新于 2026-08-24 · 中文</sub><br><sub>💡 内容蒸馏自 B 站 UP 主「网文徐掌柜」的拆书视频，含其原话金句</sub>

- **[AutoWriter](https://github.com/sinfiny/AutoWriter)** · ★ 6<br>34 个英文写作 skill：Sanderson 方法论套件、网连载谋略与悬念公平性、潜台词、叙述密度、因果世界观，外加自主写作循环<br><sub>阶段：设定 · 人物 · 大纲 · 正文 · 审稿</sub><br><sub>更新于 2026-04-30 💤 · 英文 · 34 个 skill</sub><br><sub>💡 主 README 只介绍未完成的 Elixir 循环，skill 说明见 skills/README.md；另含若干非虚构和营销类 skill</sub>

```bash
# 默认命令基于 skills CLI，未逐个验证，以各仓库 README 为准
# creative-writing-skills
npx skills add haowjy/creative-writing-skills
# agent-skills
npx skills add jwynia/agent-skills
# novel-writing
npx skills add wgwtest/novel-writing
# writing-skills
npx skills add Calliope-Editor/writing-skills
# inkcraft-writing-skills
npx skills add Fei2411/inkcraft-writing-skills
# wangwen-writing-skill-kit
npx skills add hyi1233/wangwen-writing-skill-kit
# AutoWriter
npx skills add sinfiny/AutoWriter
```

<a id="group-beyond"></a>
### 延伸：互动小说 · 改编

把小说变成互动故事、游戏或漫画。改编成短剧剧本的见上面「剧本 · 短剧」。

- **[novel-to-game](https://github.com/zenstory-ai/novel-to-game)** · ★ 1.4k<br>小说改编游戏：带原文出处的设计文档、网页游戏构建与基于证据的 QA，附三个可玩示例<br><sub>阶段：设定 · 改编</sub><br><sub>更新于 2026-11-27 · 多语言 · 5 个 skill · MIT</sub>

- **[novel_to_comic](https://github.com/aiskyhub/novel_to_comic)** · ★ 65<br>小说忠实改编漫画的 Codex 插件：剧本先行、多角色子代理审校、整页提示词逐页生成、导出手机竖屏漫画<br><sub>阶段：改编</sub><br><sub>更新于 2026-10-12 · 中文</sub><br><sub>💡 多子代理运行，token 消耗大；需要能出图的模型</sub>

- **[interactive-fiction-skill](https://github.com/Treasure-hub-agent/interactive-fiction-skill)** · ★ 44<br>选项驱动的互动小说：你选，它写，装进 AI 助手即可玩<br><sub>阶段：正文</sub><br><sub>更新于 2026-10-18 · 多语言 · MIT</sub>

- **[velvet-ascent-skill](https://github.com/ruijayfeng/velvet-ascent-skill)** · ★ 36<br>中文成人向后宫养成文字游戏 GM：角色分 6 阶段推进关系，NSFW 档位 0-4 可调，8 文件记忆世界、人物与伏笔，结束后可导出小说<br><sub>阶段：人物 · 正文 · 记忆</sub><br><sub>更新于 2026-07-13 · 中文 · MIT</sub><br><sub>💡 用 npx @ruizhefeng/velvet-ascent-skill 安装，默认装到 ~/.agents/skills/velvet-ascent，可用 --target 改路径；支持切换女性向剧情</sub>

- **[codex-novel-to-comic-studio](https://github.com/lhfer/codex-novel-to-comic-studio)** · ★ 29<br>EPUB/TXT 小说改编漫画：版权声明关口、故事与视觉圣经、分页剧本和分镜、image2 整页生成、导出 PDF/CBZ<br><sub>阶段：改编</sub><br><sub>更新于 2026-05-19 💤 · 英文 · 13 个 skill · MIT</sub><br><sub>💡 依赖 Codex image2 出图；README 另有中文、日文版</sub>

- **[soul-killer](https://github.com/Xeonice/soul-killer)** · ★ 28<br>从任意人物的公开数字足迹提取身份、语言风格和行为模式，蒸馏成角色，再和世界观合成可游玩的 Galgame 剧本 skill<br><sub>阶段：人物 · 改编</sub><br><sub>更新于 2026-04-15 💤 · 🧩 应用 · 多语言 · GPL-3.0</sub><br><sub>💡 CLI 工具（TypeScript 源码在仓库），导出的 .skill 档案在 Claude Code / OpenClaw 里游玩；官方安装脚本从作者的 Cloudflare 下载二进制，也可以从源码构建</sub>

- **[fanfic-roleplay-design](https://github.com/unknowlei/fanfic-roleplay-design)** · ★ 21<br>同人角色扮演设计：联网整理原作资料，生成或合并 SillyTavern 世界书，分还原模式与人物模式，可按主线阶段配置 MVU 变量<br><sub>阶段：设定 · 人物 · 改编</sub><br><sub>更新于 2026-10-06 · 英文</sub><br><sub>💡 产物是 SillyTavern 世界书 JSON；MVU/EJS 功能需预装 Tavern Helper 与 MVU</sub>

- **[interactive-novel](https://github.com/din1919/interactive-novel)** · ★ 12<br>把小说片段变成可游玩的互动故事：提取世界状态和人物，用户扮演其中角色，系统接管 NPC 与世界反应，带分层记忆和存读档<br><sub>阶段：改编</sub><br><sub>更新于 2026-06-16 · 中文 · MIT</sub><br><sub>💡 skill 在 interactive-novel/ 子目录；附 state-helper.js（Node）做存读档和一致性检查；含 NSFW 协议</sub>

- **[codex-noval-2-manga](https://github.com/FA-T-T/codex-noval-2-manga)** · ★ 5<br>Codex 小说改漫画 skill 套件：把小说改成漫画页脚本、视觉设计和角色参考图，再写成 GPT Image 2 直出页面的提示词<br><sub>阶段：改编</sub><br><sub>更新于 2026-05-02 💤 · 英文 · 4 个 skill · Apache-2.0</sub><br><sub>💡 渲染需另装 gpt-image-2-skill</sub>

- **[galforge](https://github.com/lyra-planet/galforge)** · ★ 5<br>一句话做出可玩的像素视觉小说：agent 写剧本、分支和多结局，立绘、场景、配乐全用代码现写，不用图片素材<br><sub>阶段：大纲 · 正文</sub><br><sub>更新于 2026-11-02 · 中文 · MIT</sub><br><sub>💡 附试玩、截图和台词导出脚本，示例作品能在线试玩。2026-11 新建</sub>

```bash
# 默认命令基于 skills CLI，未逐个验证，以各仓库 README 为准
# novel-to-game
npx skills add zenstory-ai/novel-to-game
# novel_to_comic
npx skills add aiskyhub/novel_to_comic
# interactive-fiction-skill
npx skills add Treasure-hub-agent/interactive-fiction-skill
# velvet-ascent-skill
npx skills add ruijayfeng/velvet-ascent-skill
# codex-novel-to-comic-studio
npx skills add lhfer/codex-novel-to-comic-studio
# fanfic-roleplay-design
npx skills add unknowlei/fanfic-roleplay-design
# interactive-novel
npx skills add din1919/interactive-novel
# codex-noval-2-manga
npx skills add FA-T-T/codex-noval-2-manga
# galforge
npx skills add lyra-planet/galforge
```

<a id="group-translate"></a>
### 翻译 · 出海

外文小说译成中文、网文译成外文出海，以及轻小说、视觉小说的翻译。

- **[AiNiee](https://github.com/NEKOparapa/AiNiee)** · ★ 6.6k<br>AI 翻译桌面工具：EPUB/TXT 小说、RPG 与 Ren'Py 游戏文本、字幕、文档，支持术语表、禁翻表、AI 润色<br><sub>阶段：翻译</sub><br><sub>更新于 2026-12-05 · 🧩 应用 · 中文 · AGPL-3.0</sub><br><sub>💡 AGPL-3.0。Release 是打包版，源码在仓库里。游戏文本要先用 MTool、Translator++ 等工具提取</sub>

- **[GalTransl](https://github.com/GalTransl/GalTransl)** · ★ 2.5k<br>Galgame 自动翻译工具：桌面 GUI 加 Agent 模式，GPT 字典、译前译后字典、断点续翻，也能翻 EPUB 和字幕<br><sub>阶段：翻译</sub><br><sub>更新于 2026-12-03 · 🧩 应用 · 中文 · GPL-3.0</sub><br><sub>💡 GPL-3.0。Release 有各平台打包版，源码在仓库里。解包和注入要配合 GARbro 等外部工具。作者要求：没经过全文校对就发布的，标明是 AI 翻译补丁</sub>

- **[ainiee-translate-skill](https://github.com/xuanji86/ainiee-translate-skill)** · ★ 44<br>让 agent 当翻译引擎的整书翻译插件：锁定术语表、断点续翻、多 agent 并行、对抗式审校，读写 EPUB/TXT/RPY 等格式<br><sub>阶段：翻译</sub><br><sub>更新于 2026-11-29 · 中文 · AGPL-3.0</sub><br><sub>💡 不限语言对，README 与示例以外文译中文为主。解析/导出模块改写自 NEKOparapa/AiNiee（AGPL），能导入 AiNiee 工程和 profile。要自建 Python venv，并设 SKILL_DIR、AINIEE_PY 环境变量</sub>

- **[chuanban-jp-novel-translator](https://github.com/Anarcadia/chuanban-jp-novel-translator)** · ★ 12<br>日译中长篇小说 skill 组：主调度串行派单章 subagent，维护术语表和章节摘要，断点续翻，审改分离润色，合并后做 EPUB<br><sub>阶段：翻译</sub><br><sub>更新于 2026-11-04 · 中文 · 11 个 skill</sub><br><sub>💡 作者推荐 Claude Opus，或走官方源的 DeepSeek-V4-Pro，其他来源容易被审核拒译。scripts/ 要留在包里，skill 中的 {SCRIPTS_DIR} 换成绝对路径。同作者另有 Proma 平台版</sub>

- **[codex-visual-novel-translation](https://github.com/9029kazuki/codex-visual-novel-translation)** · ★ 5<br>Galgame 日译简中 skill：调研引擎与解包，建术语和人设 Bible，按整场景翻译、独立审校，回封、诊断字体、实机 QA<br><sub>阶段：翻译</sub><br><sub>更新于 2026-09-07 · 中文 · 2 个 skill · MIT</sub><br><sub>💡 另附可配置语言对的英文版 skill。解包工具（如 GARbro）要自备，具体引擎得按游戏版本调研</sub>

- **[glossary-review-skill](https://github.com/oodadoudou/glossary-review-skill)** · ★ 1<br>韩中/日中小说术语表 xlsx 审查：逐词联网搜索并对照上下文，统一人名和组织译名，确认提案后写回<br><sub>阶段：翻译</sub><br><sub>更新于 2026-04-26 💤 · 中文 · MIT</sub><br><sub>💡 要准备参考原文 output_detail.txt 和 background.txt。确认后直接覆盖原 xlsx。最后一次提交在 2026-04，接近 6 个月线</sub>

- **[renpy-translate](https://github.com/loggg4823-create/renpy-translate)** · ★ 1<br>Ren'Py 视觉小说汉化 skill 加脚本：分析项目、提取对白，调 DeepSeek/OpenAI/Claude 翻译，生成 tl 文件，断点续传<br><sub>阶段：翻译</sub><br><sub>更新于 2026-06-20 · 中文 · MIT</sub><br><sub>💡 翻译由脚本直接调 API，要自备 Key。仓库只有一次提交</sub>

- **[web-novel-library](https://github.com/Cheng-cheng9669/web-novel-library)** · ★ 1<br>连载网文增量翻译资料库：章节 SHA-256 清单，检测缺章和源文变更，标记过期译文，生成翻译计划并记录状态<br><sub>阶段：翻译</sub><br><sub>更新于 2026-08-14 · 英文 · MIT</sub><br><sub>💡 只导入本地章节文件，不带抓取器。翻译规范里有日轻译简中的要点</sub>

- **[galgame-skill](https://github.com/waw1w1/galgame-skill)** · ★ 0<br>Galgame／视觉小说译成中文的 skill：统一术语与称呼，保持多路线连续，分批自审、整线纠错，脚本检查 ID/变量/标签<br><sub>阶段：翻译</sub><br><sub>更新于 2026-09-30 · 中文</sub><br><sub>💡 仓库没有开源许可证。只有用户明确授权时才启用子代理</sub>

- **[jp-ln-ocr-epub-skill](https://github.com/Katiros/jp-ln-ocr-epub-skill)** · ★ 0<br>日轻竖排扫图用 PaddleOCR 识别，再用 DeepSeek 日译中、出 Word 审阅稿：术语表、ruby 处理、低置信重试、质量闸门<br><sub>阶段：翻译</sub><br><sub>更新于 2026-07-12 · 英文</sub><br><sub>💡 安装脚本只有 Windows PowerShell 版。EPUB 自动制作还没实现。wiki 术语导入默认指向《魔法禁书目录》的灰机 wiki，可以改</sub>

- **[novel-convert-agent](https://github.com/NguyenVi07/novel-convert-agent)** · ★ 0<br>中文网文批量译成越南语 convert 体的项目模板：每批 10 章，自动维护人物、设定、剧情摘要和断点<br><sub>阶段：翻译</sub><br><sub>更新于 2026-10-03 · 英文</sub><br><sub>💡 作者只在 Antigravity 上测过。skill 在 .agents/skills/ 下，须按模板目录（i/、o/、data/）使用。面向越南读者</sub>

- **[novel-localization](https://github.com/tinrin-kiri/novel-localization)** · ★ 0<br>长篇小说本地化 skill 加项目模板：分类术语表、未决专名记录、逐章原文对照草稿，导出 TXT/HTML/EPUB<br><sub>阶段：翻译</sub><br><sub>更新于 2026-07-02 · 英文 · MIT</sub><br><sub>💡 模板默认译成简体中文。附带的成为小说家吧（なろう）脚本只抓目录。仓库只有一次提交</sub>

- **[novel-translate](https://github.com/MarkfuGod/novel-translate)** · ★ 0<br>Cursor skill：抓取 AO3、FanFiction.net、Royal Road、Wattpad 等站章节，经 OpenAI 兼容接口译成中文，可续跑<br><sub>阶段：翻译</sub><br><sub>更新于 2026-06-25 · 英文 · MIT</sub><br><sub>📚 Royal Road</sub><br><sub>💡 默认译成简中，可改。FanFiction.net 用 cloudscraper 绕过 Cloudflare；需要登录或付费的章节不处理。仓库只有一次提交</sub>

- **[translate-novel](https://github.com/yqrsmion/translate-novel)** · ★ 0<br>整本小说 txt 翻译 skill：边界感知切块、串行逐块翻译、段落 1:1 对齐加 V1–V12 校验、崩溃可续、确定性合并<br><sub>阶段：翻译</sub><br><sub>更新于 2026-10-06 · 中文 · MIT</sub><br><sub>💡 语言对用环境变量设定，内置日译简中的标点规范。只输出纯文本 txt。配了 NOVEL_LLM_* 时脚本会直接调 API</sub>

- **[zh-vi-novel-translation](https://github.com/duongmkqn005-ai/zh-vi-novel-translation)** · ★ 0<br>中文小说译越南语 skill：人名用汉越音，按说话方向定称呼，术语表与作品记忆，查证网络梗，校改 convert 稿<br><sub>阶段：翻译</sub><br><sub>更新于 2026-10-05 · 多语言 · MIT</sub><br><sub>💡 skill 正文和 README 是越南语，面向越南译者。另写了 Antigravity、Hermes 的装法。账号和仓库同一天创建</sub>

```bash
# 默认命令基于 skills CLI，未逐个验证，以各仓库 README 为准
# ainiee-translate-skill
npx skills add xuanji86/ainiee-translate-skill
# chuanban-jp-novel-translator
npx skills add Anarcadia/chuanban-jp-novel-translator
# codex-visual-novel-translation
npx skills add 9029kazuki/codex-visual-novel-translation
# glossary-review-skill
npx skills add oodadoudou/glossary-review-skill
# renpy-translate
npx skills add loggg4823-create/renpy-translate
# web-novel-library
npx skills add Cheng-cheng9669/web-novel-library
# galgame-skill
npx skills add waw1w1/galgame-skill
# jp-ln-ocr-epub-skill
npx skills add Katiros/jp-ln-ocr-epub-skill
# novel-convert-agent
npx skills add NguyenVi07/novel-convert-agent
# novel-localization
npx skills add tinrin-kiri/novel-localization
# novel-translate
npx skills add MarkfuGod/novel-translate
# translate-novel
npx skills add yqrsmion/translate-novel
# zh-vi-novel-translation
npx skills add duongmkqn005-ai/zh-vi-novel-translation
```

<a id="group-sources"></a>
### 素材：小说下载 · 书源

拆书要先有原文。这里收下载小说、生成书源、抓取正文的工具，CLI 工具 agent 可以直接调用。

- **[Yuedu](https://github.com/XIU2/Yuedu)** · ★ 12.8k<br>「阅读」APP 书源合集：作者自用的 22 个精选小说书源（起点、番茄、69书吧等），提供网络导入和二维码导入<br><sub>阶段：选题</sub><br><sub>更新于 2026-08-14 · 🧩 应用 · 中文 · GPL-3.0</sub><br><sub>📚 起点 · 番茄</sub><br><sub>💡 需要配合 gedoor/legado（阅读 APP）使用；书源少，作者自己说维护不积极。在 APP 里缓存全本后可以导出 TXT</sub>

- **[so-novel](https://github.com/freeok/so-novel)** · ★ 9.3k<br>聚合多书源的小说搜索下载器（Java）：TUI、Web UI、命令行三种用法，导出 EPUB/TXT/PDF，可用 Docker 部署<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-24 · 🧩 应用 · 中文 · AGPL-3.0</sub><br><sub>💡 README 把它写成「通用网页内容处理与导出工具」；书源规则放在 rules 目录，可以自己改</sub>

- **[legado](https://github.com/aoaostar/legado)** · ★ 8.3k<br>「阅读」App 书源合集：全量约 3900 条书源，另有订阅源、净化规则、排版和朗读引擎配置，一键导入<br><sub>阶段：选题</sub><br><sub>更新于 2026-12-06 · 🧩 应用 · 中文</sub><br><sub>💡 书源由机器人定时同步更新；Git 仓库不支持一键导入，从 legado.aoaostar.com 导入</sub>

- **[PixivBatchDownloader](https://github.com/xuejianxianzun/PixivBatchDownloader)** · ★ 5.9k<br>Pixiv 批量下载浏览器扩展：按用户、收藏、排行、搜索结果批量下插画和小说，小说存成 TXT 或 EPUB<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-23 · 🧩 应用 · 多语言 · GPL-3.0</sub><br><sub>💡 以插画为主，小说是其中一项功能；界面有简繁中文、日、英、韩、俄</sub>

- **[work_crawler](https://github.com/kanasimi/work_crawler)** · ★ 4.4k<br>Node.js 小说漫画批量下载器：小说部分覆盖起点、笔趣阁系、成为小说家吧、カクヨム等站，输出 EPUB，有 Electron 界面<br><sub>阶段：选题</sub><br><sub>更新于 2026-10-12 · 🧩 应用 · 多语言</sub><br><sub>📚 起点</sub><br><sub>💡 约六成站点模块是漫画。Release 安装包还停在 2022 年的 v2.14，近两年的修复要从源码运行才能用上</sub>

- **[Tomato-Novel-Downloader](https://github.com/zhongbai2333/Tomato-Novel-Downloader)** · ★ 4.4k<br>番茄小说下载器（Rust）：TUI 与 Web UI 搜索下载，导出 TXT/EPUB/PDF，可附段评、生成 Edge TTS 有声书<br><sub>阶段：选题</sub><br><sub>更新于 2026-12-02 · 🧩 应用 · 中文 · MIT</sub><br><sub>📚 番茄</sub><br><sub>💡 由 Dlmily/Tomato-Novel-Downloader-Lite 的 Python 版改写成 Rust，另加 EPUB、断点续传、搜索、Web UI。默认构建依赖不公开的 Official-API crate，第三方正文接口地址和 token 也不开源；公开源码用 Cargo_no_official.toml 构建，此模式没有搜索和段评。命令行只能更新已下载的书，新书要用 TUI 或 Web UI</sub>

- **[lightnovel-crawler](https://github.com/lncrawl/lightnovel-crawler)** · ★ 2.7k<br>英文网文/轻小说爬虫：361 个站点（含 Royal Road、Webnovel），一条命令生成 EPUB/TXT 等，另有自建 Web 书库与翻译<br><sub>阶段：选题</sub><br><sub>更新于 2026-12-04 · 🧩 应用 · 英文 · 7 个 skill · GPL-3.0</sub><br><sub>📚 Royal Road</sub><br><sub>💡 pip install lightnovel-crawler 安装。原仓库 dipu-bd/lightnovel-crawler，现在转到 lncrawl 组织，旧地址会自动跳转</sub>

- **[fanqienovel-downloader](https://github.com/ying-ck/fanqienovel-downloader)** · ★ 2.5k<br>番茄小说 Python 下载器：命令行按 ID/链接下载、搜索、批量和更新已下书目，另有 Web 版队列与在线阅读，导出 TXT/EPUB<br><sub>阶段：选题</sub><br><sub>更新于 2026-08-16 · 🧩 应用 · 中文 · AGPL-3.0</sub><br><sub>📚 番茄</sub><br><sub>💡 Web 版可以用 Docker 跑；Release 里的 exe 是打包版，源码在 src/。2026-07 社区 PR 改用 curl_cffi 应对反爬</sub>

- **[novel-downloader](https://github.com/404-novel-project/novel-downloader)** · ★ 2.1k<br>通用小说下载油猴脚本：在目录页一键下载，覆盖起点、晋江、番茄、七猫、SF、ESJ、轻小说文库等百余站，输出 TXT+EPUB<br><sub>阶段：选题</sub><br><sub>更新于 2026-12-06 · 🧩 应用 · 中文 · 2 个 skill · AGPL-3.0</sub><br><sub>📚 起点 · 晋江 · 番茄 · 七猫</sub><br><sub>💡 对无登录墙的站点，经你同意后会把详情页/目录页存档到 archive.org，并上报 IP、UA 等信息。晋江、番茄可能要手动做字体匹配，晋江章节可填 App token。仓库里的 .claude/skills 是维护者开发用的，不是写作 skill</sub>

- **[Novel](https://github.com/tickmao/Novel)** · ★ 2k<br>书源合集：阅读（Legado）约 1000 个、香色闺阁 1274 个书源，附净化规则、TTS 配置、字体和主题，Actions 每天校验<br><sub>阶段：选题</sub><br><sub>更新于 2026-12-07 · 🧩 应用 · 中文 · MIT</sub><br><sub>💡 书源要先过自动运行校验才会发布；爱阅书香的书源链接到第三方仓库</sub>

- **[PixivSource](https://github.com/DowneyRem/PixivSource)** · ★ 1.2k<br>「阅读」App 的 Pixiv 小说书源：搜索、发现、单篇与系列、插图，另含 Linpx 和兽人小说两个源<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-14 · 🧩 应用 · 中文</sub><br><sub>💡 要登录 Pixiv 账号；README 推荐配合 Luoyacheng/legado-E 使用</sub>

- **[read](https://github.com/liufuyou/read)** · ★ 848<br>「阅读」App 书源索引：汇集 XIU2、Yiove、YCK 等多家小说书源，另有筛过的 267 条和 714 条两份，附导入步骤和分支版本对照<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-21 · 🧩 应用 · 中文 · CC-BY-SA-4.0</sub><br><sub>💡 gedoor/legado 原仓库 2026 年已清空，README 列了还在更新的分支；只做链接汇总，书源字段照抄上游</sub>

- **[go-novel-dl](https://github.com/guohuiyuan/go-novel-dl)** · ★ 425<br>Go 多站小说下载器：CLI、Web UI 和桌面壳，跨站聚合搜索，覆盖 ESJ、SF、刺猬猫、起点、番茄等，导出 TXT/EPUB/HTML<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-26 · 🧩 应用 · 中文 · AGPL-3.0</sub><br><sub>📚 起点 · 番茄</sub><br><sub>💡 docs/architecture.md 写明沿用 Python 版 novel-downloader 的结构（应为 saudadez21/novel-downloader），这里用 Go 重写，另加了 Web UI、聚合搜索、书架和阅读器</sub>

- **[bilinovel-download](https://github.com/ShqWW/bilinovel-download)** · ★ 374<br>哔哩轻小说（linovelib）与哔哩漫画下载器：Fluent 风格 GUI 加命令行，按卷打包 EPUB，插图自动排版<br><sub>阶段：选题</sub><br><sub>更新于 2026-07-27 · 🧩 应用 · 中文</sub><br><sub>💡 只支持 Windows 10 及以上，要装 Edge 浏览器；从源码运行先 pip install -r requirements.txt</sub>

- **[legado-source-generator](https://github.com/z1131392774/legado-source-generator)** · ★ 254<br>Chrome/Firefox 扩展：在小说网页上点选元素，生成「阅读」书源的搜索、发现、详情、目录、正文规则并导出 JSON<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-10 · 🧩 应用 · 中文 · MIT</sub><br><sub>💡 README 写明整个项目由 AI 辅助生成（vibe coding），建议用前自己看一遍代码。同作者另有让 AI 编写调试书源的 legado-book-source-skill</sub>

- **[book-source-creator-skill](https://github.com/Narylr350/book-source-creator-skill)** · ★ 229<br>输入小说网站地址，分析站点结构生成「阅读/Legado」书源 JSON 或 JS，并验证搜索、详情、目录、正文四条链路<br><sub>阶段：选题</sub><br><sub>更新于 2026-12-02 · 中文</sub><br><sub>💡 推荐从 Releases 下载 zip，解压后把 legado-book-source-generator 放进 ~/.claude/skills 或 $CODEX_HOME/skills；验证环节可能用到 Java、adb 或安卓设备</sub>

- **[lightnovel-pydownloader](https://github.com/ilusrdbb/lightnovel-pydownloader)** · ★ 172<br>日轻翻译站爬虫：支持 ESJ、轻之国度、真白萌、百合会，按白名单或收藏批量导出 EPUB/TXT，有 CLI 和 GUI<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-26 · 🧩 应用 · 中文 · MIT</sub><br><sub>💡 真白萌、百合会要用本机 Chrome 过 Cloudflare/WAF；作者提示 3.5.x 版本可能回退</sub>

- **[wenku8-downloader](https://github.com/Messiahhh/wenku8-downloader)** · ★ 166<br>轻小说文库命令行下载器（Node.js）：搜索、榜单、按 ID 下载，章节与插图断点续传，输出经 EPUBCheck 校验的 EPUB 3<br><sub>阶段：选题</sub><br><sub>更新于 2026-06-18 · 🧩 应用 · 中文</sub><br><sub>💡 npm install -g wenku8 安装；首次要 wenku8 login 粘贴 Cookie。只出 EPUB。2026-06 整体用 AI 重写过</sub>

- **[FanqieNovelDownloader](https://github.com/rainyautumn1/FanqieNovelDownloader)** · ★ 117<br>番茄小说桌面下载器（PySide6）：内置浏览器登录，单本按章节范围或按榜单批量下载，导出 TXT/EPUB/Markdown<br><sub>阶段：选题</sub><br><sub>更新于 2026-05-13 💤 · 🧩 应用 · 中文 · GPL-3.0</sub><br><sub>📚 番茄</sub><br><sub>💡 最近一次提交是 2026-05 的 macOS 适配；完整内容要在内置浏览器里登录账号才能拿到</sub>

- **[legado-hub](https://github.com/XziXmn/legado-hub)** · ★ 78<br>自托管的「阅读」后端书源服务：书源统一维护，服务端抓取缓存章节，主源只给 VIP 预览时从候选源补全，多人共享书库<br><sub>阶段：选题</sub><br><sub>更新于 2026-10-30 · 🧩 应用 · 中文 · MIT</sub><br><sub>💡 要自己部署服务端（Python）；配套阅读客户端是同作者的 XziXmn/legado-X</sub>

- **[esj-novel-downloader](https://github.com/mikoto710/esj-novel-downloader)** · ★ 60<br>ESJZone 油猴脚本：详情页和论坛页全本或按章节范围下载，导出 TXT/EPUB/HTML，含插图、断点续传和密码章节处理<br><sub>阶段：选题</sub><br><sub>更新于 2026-12-06 · 🧩 应用 · 中文 · MIT</sub><br><sub>💡 README 注明抓取逻辑参考 ZALin/ESJ-novel-backup。仓库里的 .codex/skills 是开发维护用的</sub>

- **[mcp-server-fanqie](https://github.com/fysh1010/mcp-server-fanqie)** · ★ 60<br>番茄小说 MCP 和独立 Skill：搜书、看目录和官网可见正文、读书评；扫码登录后读自己的书架、进度和划线<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-30 · 中文 · MIT</sub><br><sub>📚 番茄</sub><br><sub>💡 只读官网公开可见的章节；需要 Node.js 22+。当前版本没发到 npm，旧 npm 包功能不全，要从源码或 Release 装；另有 DeepSeek Harness 图形插件</sub>

- **[Yamibo_Downloader](https://github.com/RRRRUDDDD/Yamibo_Downloader)** · ★ 44<br>百合会论坛油猴脚本：按一楼目录或楼主楼层抓取连载帖、标签合集，按章节筛选后导出 EPUB3/TXT，含插图<br><sub>阶段：选题</sub><br><sub>更新于 2026-07-10 · 🧩 应用 · 中文 · MIT</sub>

- **[jjwxc-downloader](https://github.com/tracywong117/jjwxc-downloader)** · ★ 28<br>晋江文学城免费章节下载脚本：用 Selenium 抓成 TXT，附 TXT 转 EPUB（带封面和目录）<br><sub>阶段：选题</sub><br><sub>更新于 2026-06-28 · 🧩 应用 · 中文 · MIT</sub><br><sub>📚 晋江</sub><br><sub>💡 只能下免费章节，需自备与 Chrome 同版本的 ChromeDriver。2024 年以后只有 2026-06 一次修复提交</sub>

- **[wenku2epub](https://github.com/Summerburier/wenku2epub)** · ★ 27<br>轻小说文库（wenku8）下载器（Rust）：整本或多选分卷，生成 EPUB 2/3，封面可选网站封面、卷首插图或本地图片<br><sub>阶段：选题</sub><br><sub>更新于 2026-10-28 · 🧩 应用 · 中文</sub>

- **[so-novel-rs](https://github.com/AhJxs/so-novel-rs)** · ★ 24<br>So Novel 的 Rust 桌面版：多书源并发搜索、选章下载、简繁转换，导出 EPUB/TXT/HTML/PDF，带书源管理和测速<br><sub>阶段：选题</sub><br><sub>更新于 2026-12-03 · 🧩 应用 · 中文 · AGPL-3.0</sub><br><sub>💡 和 freeok/so-novel 同名，书源规则也放在 ~/.sonovel/rules，README 没写和原版的关系</sub>

- **[SFNovel-ReaderProject](https://github.com/Mios-dream/SFNovel-ReaderProject)** · ★ 21<br>菠萝包轻小说（SF）阅读下载桌面应用：搜索作品，按卷或章节下载正文存为 Markdown，下载有声章节 MP3，断点续下<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-22 · 🧩 应用 · 中文</sub><br><sub>💡 Tauri 2 + Rust 写的本地应用；也能看漫画和听有声章节</sub>

- **[novel-downloader](https://github.com/spiritLHLS/novel-downloader)** · ★ 17<br>异步小说下载工具包（Python）：插件式站点解析、断点续爬，导出 TXT/EPUB/HTML，去广告、繁简转换，图片章节可 OCR<br><sub>阶段：选题</sub><br><sub>更新于 2026-12-06 · 🧩 应用 · 中文 · MIT</sub><br><sub>💡 README 写明基于 saudadez21/novel-downloader（2025-12 后没再更新）继续维护，每天同步内置的「阅读」书源；部分站点要手动配 Cookie</sub>

- **[wenku8-downloader](https://github.com/fateking27/wenku8-downloader)** · ★ 16<br>轻小说文库命令行下载器（Bun）：按 ID/书名/作者搜索或看榜单，整本或分卷导出 EPUB/TXT，可只下插图、配代理池<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-03 · 🧩 应用 · 中文 · MIT</sub><br><sub>💡 和 Messiahhh/wenku8-downloader 同名但代码独立；这个多了 TXT 输出和已下架小说下载。Release 是打包好的 exe，也可 bun install 后从源码跑</sub>

- **[novelDownloader](https://github.com/nanachi1212/novelDownloader)** · ★ 12<br>通用小说下载器（Python）：GUI 下载队列加 CLI，适配 69书吧、多个台湾小说站和番茄，过滤广告后导出 TXT/EPUB<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-01 · 🧩 应用 · 中文</sub><br><sub>📚 番茄</sub><br><sub>💡 界面和文档是繁体中文。番茄只有预览的章节，交给内附的 zhongbai2333/Tomato-Novel-Downloader v2.4.15 exe 取全文（仓库里也提交了这个 12MB exe，大小和 NOTICE 里的 SHA256 与上游 Release 一致）。2026-07 新建</sub>

- **[novel-downloader](https://github.com/lingyi-ling/novel-downloader)** · ★ 11<br>小说下载工具包：59 个站点聚合搜索、84 个站点下载，断点续爬、多格式导出，有命令行、本地 REST API、桌面和安卓端<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-24 · 🧩 应用 · 中文 · MIT</sub><br><sub>💡 同样源自 saudadez21/novel-downloader（LICENSE 保留了原作者的版权行，README 没写），另加了 REST API、桌面和安卓端；还内置 28 个音乐平台下载</sub>

- **[FanqieCLI](https://github.com/addallno/FanqieCLI)** · ★ 10<br>番茄小说下载命令行（Rust）：搜索、按章节范围下载导出 TXT/EPUB、增量更新、书架管理，还能下官方有声书<br><sub>阶段：选题</sub><br><sub>更新于 2026-12-06 · 🧩 应用 · 中文 · GPL-3.0</sub><br><sub>📚 番茄</sub><br><sub>💡 子命令能用管道串起来（fn），适合脚本和 agent 调用；另带文字转语音</sub>

- **[FXdownloader](https://github.com/halei0v0/FXdownloader)** · ★ 10<br>多源小说下载：八个站点（含番茄）聚合搜索、跨源分工下载与三层重试、番茄字体解密、断点续传，自带排行榜和阅读器<br><sub>阶段：选题</sub><br><sub>更新于 2026-07-26 · 🧩 应用 · 中文</sub><br><sub>📚 番茄</sub><br><sub>💡 Python 源码在仓库，Web 界面，也可用 Docker 运行；仓库里附带了下载好的示例小说和书库数据</sub>

- **[novel-downloader](https://github.com/George01230123/novel-downloader)** · ★ 9<br>Windows 小说下载器：按书名搜索、勾选章节、导出 UTF-8 TXT，内置番茄和笔趣阁两版共三个源，可自动挑最快的源<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-05 · 🧩 应用 · 中文 · MIT</sub><br><sub>📚 番茄</sub><br><sub>💡 C# 源码在仓库，编译出来是一个约 220 KB 的单文件 exe，依赖系统自带的 .NET Framework 4.8</sub>

- **[QQBrowser_novel_switch](https://github.com/BaldYang/QQBrowser_novel_switch)** · ★ 8<br>安卓工具：把 QQ 浏览器里已下载的小说网页缓存提取、分段、合并成可读的 TXT<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-07 · 🧩 应用 · 中文 · MIT</sub><br><sub>💡 要先在 QQ 浏览器里下载小说（看广告或开会员）；Android 11 以上要用 Shizuku 授权；暂不支持 HarmonyOS 3 及以上和 iOS</sub>

- **[BiliNovelDownloader](https://github.com/allen3206/BiliNovelDownloader)** · ★ 7<br>哔哩轻小说下载图形界面：预览书讯，按分卷范围下载 EPUB，自动同时输出简体和繁体两份<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-09 · 🧩 应用 · 中文 · MIT</sub><br><sub>💡 下载核心是 Montaro2017/bili_novel_packer，本仓库加了图形界面和 opencc 简繁转换；界面和说明是繁体中文</sub>

- **[pixiv-novel-epub](https://github.com/Luos3933/pixiv-novel-epub)** · ★ 7<br>Pixiv 小说下载与成书工具包：下系列或单篇的正文、插图、封面，清洗、拆卷、标准化校正后打包 EPUB/TXT，一条 quick 命令成书<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-16 · 🧩 应用 · 中文</sub><br><sub>💡 Python 标准库打包 EPUB；清洗不改原始下载，另存 cleaned/ 并留人工复核目录；没有声明许可证</sub>

- **[bilinovel-studio](https://github.com/Wassuhjx420/bilinovel-studio)** · ★ 6<br>哔哩轻小说下载桌面工具：解析分卷、多 Tab 并发抓取，按日轻装帧规范打包精排 EPUB，适配多看阅读<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-26 · 🧩 应用 · 中文 · MIT</sub><br><sub>💡 用 Playwright 驱动浏览器抓取；2026-10 新建</sub>

- **[novel-downloader](https://github.com/YUKI0104/novel-downloader)** · ★ 6<br>番茄猫：番茄、七猫小说 macOS 下载器，看榜搜书、整本导出 TXT，还能标出书在番茄短剧后台的申请和上架情况<br><sub>阶段：选题</sub><br><sub>更新于 2026-10-13 · 🧩 应用 · 中文</sub><br><sub>📚 番茄 · 七猫</sub><br><sub>💡 Swift 源码在仓库，需要 macOS 14+；短剧 IP 标注默认关闭；没有声明许可证</sub>

- **[fanqie-novel-downloader-skill](https://github.com/yunmegnze/fanqie-novel-downloader-skill)** · ★ 5<br>番茄小说下载 skill：给阅读链接，经 Chrome CDP 逐章抓取，解码字体加密，按章存 TXT 并汇总成 JSON<br><sub>阶段：选题</sub><br><sub>更新于 2026-05-10 💤 · 中文</sub><br><sub>📚 番茄</sub><br><sub>💡 需 Node.js 22+ 和 web-access skill 提供的 CDP 代理；字体映射表来自 ying-ck/fanqienovel-downloader；锁定章节需登录有权限的账号；README 安装地址少了 -skill 后缀</sub>

- **[tampermonkey](https://github.com/bingxl/tampermonkey)** · ★ 5<br>小说下载油猴脚本：在约 10 个小说站的目录页一键下载全本，另附作者自用的「阅读」书源<br><sub>阶段：选题</sub><br><sub>更新于 2026-11-21 · 🧩 应用 · 中文</sub><br><sub>💡 作者自用整理，没有声明许可证；支持的站点见 doc/siteList.md</sub>

```bash
# 默认命令基于 skills CLI，未逐个验证，以各仓库 README 为准
# book-source-creator-skill
npx skills add Narylr350/book-source-creator-skill
# mcp-server-fanqie
npx skills add fysh1010/mcp-server-fanqie
# fanqie-novel-downloader-skill
npx skills add yunmegnze/fanqie-novel-downloader-skill
```

<a id="group-apps"></a>
### 相关开源应用（完整应用，非 skill）

可自行部署的 AI 写小说应用，不是 skill，供对照参考。

- **[AI_NovelGenerator](https://github.com/YILING0013/AI_NovelGenerator)** · ★ 6.6k<br>本地部署的长篇小说生成应用：用雪花法从核心创意逐级展开卷、弧、场景、章纲到正文，管理角色/势力/物品/伏笔状态，AI 流程可在画布上改<br><sub>阶段：设定 · 人物 · 大纲 · 正文 · 记忆</sub><br><sub>更新于 2026-11-05 · 🧩 应用 · 多语言 · AGPL-3.0</sub><br><sub>💡 main 分支已经重写（Next.js + FastAPI + MongoDB），旧版留在 old 分支，两版数据不兼容</sub>

- **[AI-Novel-Writing-Assistant](https://github.com/ExplosiveCoderflome/AI-Novel-Writing-Assistant)** · ★ 3.6k<br>长篇小说创作工作台：自动导演从灵感推进到开书、世界观、角色、章节规划、正文与检查，含拆书、写法引擎、反 AI 规则、RAG 知识库和短篇流程<br><sub>阶段：选题 · 设定 · 人物 · 大纲 · 正文 · 记忆 · 审稿 · 改编</sub><br><sub>更新于 2026-12-06 · 🧩 应用 · 中文 · AGPL-3.0</sub><br><sub>💡 有 Windows 桌面版，也能从源码部署；能把已写章节延展成漫画分镜和短剧素材。作者另有 ani-book-skill（已收）</sub>

- **[Pagekin](https://github.com/EthanYoQ/Pagekin)** · ★ 3.1k<br>桌面长篇写作软件：前提、角色、世界观、章节蓝图、草稿、审稿、修稿、定稿逐段推进，可按阶段绑定写作 Skill，支持本地与在线模型<br><sub>阶段：设定 · 人物 · 大纲 · 正文 · 审稿</sub><br><sub>更新于 2026-12-06 · 🧩 应用 · 多语言 · GPL-3.0</sub><br><sub>💡 提供 Windows/macOS 桌面版；仓库里另有 DeepSeek Harness 插件预览版，已冻结，作者说它的能力不到桌面版一成</sub>

- **[ainovel-cli](https://github.com/voocel/ainovel-cli)** · ★ 2.4k<br>全自动长篇小说生成 CLI：确定性引擎调度 Architect/Writer/Editor 三个代理，卷弧滚动规划、七维评审、步骤级断点恢复，可随时插入修改意见<br><sub>阶段：大纲 · 正文 · 记忆 · 审稿</sub><br><sub>更新于 2026-11-28 · 🧩 应用 · 中文 · Apache-2.0</sub><br><sub>💡 主打一句话全自动成书；想逐章把关可开 /review on。可在 TUI 里看着写，也可 headless 跑在服务器上</sub>

- **[OpenFic](https://github.com/syrizelink/OpenFic)** · ★ 1.3k<br>人机协同的小说写作工具：写作编辑器加可自定义的 Prompt/Agent/工作流，维护设定、角色与伏笔，向量检索百万字项目，支持 Docker/pip/桌面版<br><sub>阶段：设定 · 人物 · 正文 · 记忆</sub><br><sub>更新于 2026-12-03 · 🧩 应用 · 多语言 · Apache-2.0</sub><br><sub>💡 定位是协同写作，不做一键成书。README 里有 API 中转商的推广链接</sub>

- **[NovelForge](https://github.com/RhythmicWave/NovelForge)** · ★ 1.3k<br>卡片式长篇创作工具：按 JSON Schema 结构化生成设定、角色、大纲卡片，用 @DSL 注入上下文、知识图谱保一致，可编排代码式工作流（含拆书）<br><sub>阶段：选题 · 设定 · 人物 · 大纲 · 正文 · 记忆</sub><br><sub>更新于 2026-09-23 · 🧩 应用 · 中文 · AGPL-3.0</sub>


<a id="by-stage"></a>
## 按创作阶段查找

卡在某一步时，从这里找能帮上忙的 skill。「专项」只覆盖 3 个以内的阶段，「综合」是全流程或多环节项目；各自按星数排序。

**选题 · 扫榜 · 拆书**（79）

- 专项（47）：[Yuedu](https://github.com/XIU2/Yuedu) · [so-novel](https://github.com/freeok/so-novel) · [legado](https://github.com/aoaostar/legado) · [PixivBatchDownloader](https://github.com/xuejianxianzun/PixivBatchDownloader) · [work_crawler](https://github.com/kanasimi/work_crawler) · [Tomato-Novel-Downloader](https://github.com/zhongbai2333/Tomato-Novel-Downloader) · [lightnovel-crawler](https://github.com/lncrawl/lightnovel-crawler) · [fanqienovel-downloader](https://github.com/ying-ck/fanqienovel-downloader) · [novel-downloader](https://github.com/404-novel-project/novel-downloader) · [Novel](https://github.com/tickmao/Novel) · [PixivSource](https://github.com/DowneyRem/PixivSource) · [read](https://github.com/liufuyou/read) · [go-novel-dl](https://github.com/guohuiyuan/go-novel-dl) · [bilinovel-download](https://github.com/ShqWW/bilinovel-download) · [legado-source-generator](https://github.com/z1131392774/legado-source-generator) · [book-source-creator-skill](https://github.com/Narylr350/book-source-creator-skill) · [lightnovel-pydownloader](https://github.com/ilusrdbb/lightnovel-pydownloader) · [wenku8-downloader](https://github.com/Messiahhh/wenku8-downloader) · [narrative-to-screen-reader](https://github.com/zhlmi/narrative-to-screen-reader) · [FanqieNovelDownloader](https://github.com/rainyautumn1/FanqieNovelDownloader) · [legado-hub](https://github.com/XziXmn/legado-hub) · [chuanban-chaishu-skills](https://github.com/Anarcadia/chuanban-chaishu-skills) · [esj-novel-downloader](https://github.com/mikoto710/esj-novel-downloader) · [mcp-server-fanqie](https://github.com/fysh1010/mcp-server-fanqie) · [Yamibo_Downloader](https://github.com/RRRRUDDDD/Yamibo_Downloader) · [fanqie-radar](https://github.com/WindXRan/fanqie-radar) · [wenfeng-skill](https://github.com/XTmingyue/wenfeng-skill) · [jjwxc-downloader](https://github.com/tracywong117/jjwxc-downloader) · [wenku2epub](https://github.com/Summerburier/wenku2epub) · [so-novel-rs](https://github.com/AhJxs/so-novel-rs) · [analyze-hit-novel](https://github.com/ciel-oliver/analyze-hit-novel) · [SFNovel-ReaderProject](https://github.com/Mios-dream/SFNovel-ReaderProject) · [novel-downloader](https://github.com/spiritLHLS/novel-downloader) · [wenku8-downloader](https://github.com/fateking27/wenku8-downloader) · [novelDownloader](https://github.com/nanachi1212/novelDownloader) · [novel-scan](https://github.com/guohuiyuan/novel-scan) · [novel-downloader](https://github.com/lingyi-ling/novel-downloader) · [FXdownloader](https://github.com/halei0v0/FXdownloader) · [FanqieCLI](https://github.com/addallno/FanqieCLI) · [novel-downloader](https://github.com/George01230123/novel-downloader) · [QQBrowser_novel_switch](https://github.com/BaldYang/QQBrowser_novel_switch) · [BiliNovelDownloader](https://github.com/allen3206/BiliNovelDownloader) · [pixiv-novel-epub](https://github.com/Luos3933/pixiv-novel-epub) · [bilinovel-studio](https://github.com/Wassuhjx420/bilinovel-studio) · [novel-downloader](https://github.com/YUKI0104/novel-downloader) · [fanqie-novel-downloader-skill](https://github.com/yunmegnze/fanqie-novel-downloader-skill) · [tampermonkey](https://github.com/bingxl/tampermonkey)
- 综合（32）：[inkos](https://github.com/Narcooo/inkos) · [oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) · [webnovel-writer](https://github.com/lingfengQAQ/webnovel-writer) · [Chinese-WebNovel-Skill](https://github.com/Tomsawyerhu/Chinese-WebNovel-Skill) · [oh-story-dsh](https://github.com/zenstory-ai/oh-story-dsh) · [screen-creative-skills](https://github.com/VanGong1999/screen-creative-skills) · [Lorn.NovelWriteSkills](https://github.com/lornshrimp/Lorn.NovelWriteSkills) · [sumeru](https://github.com/xindoo/sumeru) · [bookflow-skill](https://github.com/LanyXiaosheng/bookflow-skill) · [Distilled-Novel-Toolbox](https://github.com/dama-cyber/Distilled-Novel-Toolbox) · [chinese-webnovel-skills](https://github.com/tance-mang/chinese-webnovel-skills) · [ai-short-drama](https://github.com/Hao0321/ai-short-drama) · [oh-story-claudecode](https://github.com/qin1473692580-ux/oh-story-claudecode) · [ai-fiction-writer](https://github.com/Wooooooooood/ai-fiction-writer) · [chinese-longnovel-skill](https://github.com/xiaofeng-928/chinese-longnovel-skill) · [DaisyWriter](https://github.com/ricky-theseus/DaisyWriter) · [xt-webnovel-writing](https://github.com/xiaotiewinner/xt-webnovel-writing) · [webfiction-write](https://github.com/qingyabailu-git/webfiction-write) · [fanqie-short-story.skill](https://github.com/aby-aby111/fanqie-short-story.skill) · [emma-screenwriting-skills](https://github.com/adoria111/emma-screenwriting-skills) · [general-novel-skill](https://github.com/xiaoyuCR7/general-novel-skill) · [human-novel-writer](https://github.com/huahuakandaima/human-novel-writer) · [wangwen-writing-skill-kit](https://github.com/hyi1233/wangwen-writing-skill-kit) · [novel-assistant-skill](https://github.com/duiniwukenaihe/novel-assistant-skill) · [openwriting-skills](https://github.com/VanGong1999/openwriting-skills) · [wangwenwrite-skill](https://github.com/Thatgfsj-easyRep/wangwenwrite-skill) · [novel-writer-skill](https://github.com/liuxiao20051106-prog/novel-writer-skill) · [ai-short-drama](https://github.com/ChinaYouShen/ai-short-drama) · [open-novel-fanqie](https://github.com/kongxcer555/open-novel-fanqie) · [web-novel-master](https://github.com/tinylion1024/web-novel-master) · [novel-craft](https://github.com/dongyanyuxuana/novel-craft) · [novel-engine](https://github.com/jiangying3222880/novel-engine)

**设定 · 世界观**（47）

- 专项（4）：[novel-to-game](https://github.com/zenstory-ai/novel-to-game) · [Fanfic-background-assistant](https://github.com/Elowwwen/Fanfic-background-assistant) · [fanfic-roleplay-design](https://github.com/unknowlei/fanfic-roleplay-design) · [AI-DaLiu](https://github.com/Wanludrame/AI-DaLiu)
- 综合（43）：[webnovel-writer](https://github.com/lingfengQAQ/webnovel-writer) · [awesome-novel-agent](https://github.com/modoojunko/awesome-novel-agent) · [oh-story-dsh](https://github.com/zenstory-ai/oh-story-dsh) · [story-skills](https://github.com/danjdewhurst/story-skills) · [Lorn.NovelWriteSkills](https://github.com/lornshrimp/Lorn.NovelWriteSkills) · [sumeru](https://github.com/xindoo/sumeru) · [webnovel-writer-opencode](https://github.com/lujih/webnovel-writer-opencode) · [agent-skills](https://github.com/jwynia/agent-skills) · [Distilled-Novel-Toolbox](https://github.com/dama-cyber/Distilled-Novel-Toolbox) · [chinese-webnovel-skills](https://github.com/tance-mang/chinese-webnovel-skills) · [awesome-novel-studio](https://github.com/MJbae/awesome-novel-studio) · [tianming-skill](https://github.com/zy-zmc/tianming-skill) · [novel-harness](https://github.com/manhai934/novel-harness) · [long-novel-writer](https://github.com/jiaw-Zh/long-novel-writer) · [axu-novel](https://github.com/asass-11/axu-novel) · [ai-fiction-writer](https://github.com/Wooooooooood/ai-fiction-writer) · [dreampowers](https://github.com/skyfiredao/dreampowers) · [chinese-longnovel-skill](https://github.com/xiaofeng-928/chinese-longnovel-skill) · [DaisyWriter](https://github.com/ricky-theseus/DaisyWriter) · [ultimate-novel-creation-skill](https://github.com/Fly143/ultimate-novel-creation-skill) · [book-writer-skill](https://github.com/kshanxs/book-writer-skill) · [novel-master](https://github.com/bbroot/novel-master) · [vibe-noveling](https://github.com/TulanCN/vibe-noveling) · [webfiction-write](https://github.com/qingyabailu-git/webfiction-write) · [novel-flow-one-by-one](https://github.com/ZhangDongyang800/novel-flow-one-by-one) · [general-novel-skill](https://github.com/xiaoyuCR7/general-novel-skill) · [silver-novel-skills](https://github.com/jialanhu0915/silver-novel-skills) · [long-novelist-skill](https://github.com/tianshiemo7/long-novelist-skill) · [human-novel-writer](https://github.com/huahuakandaima/human-novel-writer) · [novel-assistant-skill](https://github.com/duiniwukenaihe/novel-assistant-skill) · [plotrail](https://github.com/waylean/plotrail) · [wangwenwrite-skill](https://github.com/Thatgfsj-easyRep/wangwenwrite-skill) · [chinese-novelist-skill](https://github.com/lvyu-cmd/chinese-novelist-skill) · [fanqie-xiaoshuo-skill](https://github.com/soultt/fanqie-xiaoshuo-skill) · [Creative-writing-skill](https://github.com/xbraindance/Creative-writing-skill) · [web-novel-writing-skill](https://github.com/XINGANLIU/web-novel-writing-skill) · [novelist-skill](https://github.com/chanceline-max/novelist-skill) · [novel-webfiction](https://github.com/zlbigger/novel-webfiction) · [open-novel-fanqie](https://github.com/kongxcer555/open-novel-fanqie) · [web-novel-master](https://github.com/tinylion1024/web-novel-master) · [AutoWriter](https://github.com/sinfiny/AutoWriter) · [novel-craft](https://github.com/dongyanyuxuana/novel-craft) · [novel-engine](https://github.com/jiangying3222880/novel-engine)

**人物 · 关系**（77）

- 专项（24）：[shanyin-screenwriting-master](https://github.com/Shanyin-ai/shanyin-screenwriting-master) · [XiaoLuo-AI-Drama-Skill](https://github.com/zhurui0523/XiaoLuo-AI-Drama-Skill) · [narrative-to-screen-reader](https://github.com/zhlmi/narrative-to-screen-reader) · [novel-to-manju](https://github.com/senmanx/novel-to-manju) · [acheng-director-skill](https://github.com/AharaOoO/acheng-director-skill) · [su-ai-short-drama](https://github.com/doublesq97-ui/su-ai-short-drama) · [chuanban-chaishu-skills](https://github.com/Anarcadia/chuanban-chaishu-skills) · [ai-short-drama](https://github.com/oiuv/ai-short-drama) · [jingju-skills](https://github.com/jxshow/jingju-skills) · [open-source-video-gen-skill](https://github.com/mini-yifan/open-source-video-gen-skill) · [velvet-ascent-skill](https://github.com/ruijayfeng/velvet-ascent-skill) · [spark-video](https://github.com/JohnKeating1997/spark-video) · [5min-drama-contest](https://github.com/SoloEnt-AI/5min-drama-contest) · [soul-killer](https://github.com/Xeonice/soul-killer) · [Comfy-H3-Director](https://github.com/MIKA6941/Comfy-H3-Director) · [ai-comic-drama-director-skills](https://github.com/djyy1031/ai-comic-drama-director-skills) · [vision_art_creator](https://github.com/ilkaydemiralay/vision_art_creator) · [ShortVideoDirector](https://github.com/wddxh/ShortVideoDirector) · [fanfic-roleplay-design](https://github.com/unknowlei/fanfic-roleplay-design) · [writing-skills](https://github.com/Calliope-Editor/writing-skills) · [chinese-epic-scene-director](https://github.com/zhouwei713/chinese-epic-scene-director) · [novel-scan](https://github.com/guohuiyuan/novel-scan) · [claude-screenwriting](https://github.com/e06084/claude-screenwriting) · [character-card-fiction-workflow-skill](https://github.com/shigehaomingzi1/character-card-fiction-workflow-skill)
- 综合（53）：[webnovel-writer](https://github.com/lingfengQAQ/webnovel-writer) · [shuohao-skills](https://github.com/eternityspring/shuohao-skills) · [drama-skills](https://github.com/zenstory-ai/drama-skills) · [screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills) · [Chinese-WebNovel-Skill](https://github.com/Tomsawyerhu/Chinese-WebNovel-Skill) · [awesome-novel-agent](https://github.com/modoojunko/awesome-novel-agent) · [oh-story-dsh](https://github.com/zenstory-ai/oh-story-dsh) · [screen-creative-skills](https://github.com/VanGong1999/screen-creative-skills) · [story-skills](https://github.com/danjdewhurst/story-skills) · [Lorn.NovelWriteSkills](https://github.com/lornshrimp/Lorn.NovelWriteSkills) · [sumeru](https://github.com/xindoo/sumeru) · [webnovel-writer-opencode](https://github.com/lujih/webnovel-writer-opencode) · [bookflow-skill](https://github.com/LanyXiaosheng/bookflow-skill) · [agent-skills](https://github.com/jwynia/agent-skills) · [Distilled-Novel-Toolbox](https://github.com/dama-cyber/Distilled-Novel-Toolbox) · [chinese-webnovel-skills](https://github.com/tance-mang/chinese-webnovel-skills) · [awesome-novel-studio](https://github.com/MJbae/awesome-novel-studio) · [tianming-skill](https://github.com/zy-zmc/tianming-skill) · [novel-harness](https://github.com/manhai934/novel-harness) · [long-novel-writer](https://github.com/jiaw-Zh/long-novel-writer) · [axu-novel](https://github.com/asass-11/axu-novel) · [ai-fiction-writer](https://github.com/Wooooooooood/ai-fiction-writer) · [dreampowers](https://github.com/skyfiredao/dreampowers) · [DaisyWriter](https://github.com/ricky-theseus/DaisyWriter) · [ultimate-novel-creation-skill](https://github.com/Fly143/ultimate-novel-creation-skill) · [book-writer-skill](https://github.com/kshanxs/book-writer-skill) · [novel-master](https://github.com/bbroot/novel-master) · [vibe-noveling](https://github.com/TulanCN/vibe-noveling) · [xt-webnovel-writing](https://github.com/xiaotiewinner/xt-webnovel-writing) · [webfiction-write](https://github.com/qingyabailu-git/webfiction-write) · [hardcore-director](https://github.com/jlam00-dev/hardcore-director) · [novel-flow-one-by-one](https://github.com/ZhangDongyang800/novel-flow-one-by-one) · [general-novel-skill](https://github.com/xiaoyuCR7/general-novel-skill) · [ai-manga-drama](https://github.com/liuxiao20051106-prog/ai-manga-drama) · [silver-novel-skills](https://github.com/jialanhu0915/silver-novel-skills) · [long-novelist-skill](https://github.com/tianshiemo7/long-novelist-skill) · [human-novel-writer](https://github.com/huahuakandaima/human-novel-writer) · [wangwen-writing-skill-kit](https://github.com/hyi1233/wangwen-writing-skill-kit) · [novel-assistant-skill](https://github.com/duiniwukenaihe/novel-assistant-skill) · [openwriting-skills](https://github.com/VanGong1999/openwriting-skills) · [plotrail](https://github.com/waylean/plotrail) · [novel-writer-skill](https://github.com/liuxiao20051106-prog/novel-writer-skill) · [chinese-novelist-skill](https://github.com/lvyu-cmd/chinese-novelist-skill) · [fanqie-xiaoshuo-skill](https://github.com/soultt/fanqie-xiaoshuo-skill) · [Creative-writing-skill](https://github.com/xbraindance/Creative-writing-skill) · [novel-craft](https://github.com/chaserr/novel-craft) · [web-novel-writing-skill](https://github.com/XINGANLIU/web-novel-writing-skill) · [novelist-skill](https://github.com/chanceline-max/novelist-skill) · [open-novel-fanqie](https://github.com/kongxcer555/open-novel-fanqie) · [web-novel-master](https://github.com/tinylion1024/web-novel-master) · [AutoWriter](https://github.com/sinfiny/AutoWriter) · [novel-craft](https://github.com/dongyanyuxuana/novel-craft) · [novel-engine](https://github.com/jiangying3222880/novel-engine)

**大纲 · 章纲 · 伏笔**（97）

- 专项（26）：[shanyin-screenwriting-master](https://github.com/Shanyin-ai/shanyin-screenwriting-master) · [ai-manju-skills](https://github.com/zhanghao123vip/ai-manju-skills) · [seedance-storyboard-generator-realman](https://github.com/liangdabiao/seedance-storyboard-generator-realman) · [novel-writing-framework](https://github.com/LAY-lgtm/novel-writing-framework) · [short-drama-production](https://github.com/suihe1/short-drama-production) · [chinese-erotic-fiction-writing](https://github.com/xWebt/chinese-erotic-fiction-writing) · [su-ai-short-drama](https://github.com/doublesq97-ui/su-ai-short-drama) · [chuanban-chaishu-skills](https://github.com/Anarcadia/chuanban-chaishu-skills) · [qianqianwriting](https://github.com/catyiqian/qianqianwriting) · [novel-writing](https://github.com/wgwtest/novel-writing) · [ai-short-drama](https://github.com/oiuv/ai-short-drama) · [jingju-skills](https://github.com/jxshow/jingju-skills) · [open-source-video-gen-skill](https://github.com/mini-yifan/open-source-video-gen-skill) · [ManjuForge](https://github.com/mengxiujie/ManjuForge) · [5min-drama-contest](https://github.com/SoloEnt-AI/5min-drama-contest) · [sun-yuchen-writing](https://github.com/AAAAAAAJ/sun-yuchen-writing) · [write-chinese-long-screenplay](https://github.com/mudden2380078550-creator/write-chinese-long-screenplay) · [ShortVideoDirector](https://github.com/wddxh/ShortVideoDirector) · [novel-to-short-drama-skill](https://github.com/wwaa34682-lab/novel-to-short-drama-skill) · [inkcraft-writing-skills](https://github.com/Fei2411/inkcraft-writing-skills) · [ai-short-drama-from-zero](https://github.com/sanxsnr/ai-short-drama-from-zero) · [kunka-screenwriting-master](https://github.com/geslie1/kunka-screenwriting-master) · [claude-screenwriting](https://github.com/e06084/claude-screenwriting) · [gushi-skill](https://github.com/pipivv/gushi-skill) · [galforge](https://github.com/lyra-planet/galforge) · [hongguo-shortdrama-screenwriting](https://github.com/zhu5859243-free/hongguo-shortdrama-screenwriting)
- 综合（71）：[inkos](https://github.com/Narcooo/inkos) · [oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) · [webnovel-writer](https://github.com/lingfengQAQ/webnovel-writer) · [shuohao-skills](https://github.com/eternityspring/shuohao-skills) · [chinese-novelist-skill](https://github.com/PenglongHuang/chinese-novelist-skill) · [screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills) · [Chinese-WebNovel-Skill](https://github.com/Tomsawyerhu/Chinese-WebNovel-Skill) · [awesome-novel-agent](https://github.com/modoojunko/awesome-novel-agent) · [oh-story-dsh](https://github.com/zenstory-ai/oh-story-dsh) · [short-drama-factory](https://github.com/lixiaoxiao9888-create/short-drama-factory) · [creative-writing-skills](https://github.com/haowjy/creative-writing-skills) · [screen-creative-skills](https://github.com/VanGong1999/screen-creative-skills) · [story-skills](https://github.com/danjdewhurst/story-skills) · [Lorn.NovelWriteSkills](https://github.com/lornshrimp/Lorn.NovelWriteSkills) · [sumeru](https://github.com/xindoo/sumeru) · [webnovel-writer-opencode](https://github.com/lujih/webnovel-writer-opencode) · [bookflow-skill](https://github.com/LanyXiaosheng/bookflow-skill) · [agent-skills](https://github.com/jwynia/agent-skills) · [Distilled-Novel-Toolbox](https://github.com/dama-cyber/Distilled-Novel-Toolbox) · [chinese-webnovel-skills](https://github.com/tance-mang/chinese-webnovel-skills) · [awesome-novel-studio](https://github.com/MJbae/awesome-novel-studio) · [tianming-skill](https://github.com/zy-zmc/tianming-skill) · [novel-harness](https://github.com/manhai934/novel-harness) · [ani-book-skill](https://github.com/ExplosiveCoderflome/ani-book-skill) · [long-novel-writer](https://github.com/jiaw-Zh/long-novel-writer) · [fanqie-novel-skill](https://github.com/304769384-png/fanqie-novel-skill) · [ai-short-drama](https://github.com/Hao0321/ai-short-drama) · [axu-novel](https://github.com/asass-11/axu-novel) · [oh-story-claudecode](https://github.com/qin1473692580-ux/oh-story-claudecode) · [ai-fiction-writer](https://github.com/Wooooooooood/ai-fiction-writer) · [dreampowers](https://github.com/skyfiredao/dreampowers) · [chinese-longnovel-skill](https://github.com/xiaofeng-928/chinese-longnovel-skill) · [DaisyWriter](https://github.com/ricky-theseus/DaisyWriter) · [ultimate-novel-creation-skill](https://github.com/Fly143/ultimate-novel-creation-skill) · [book-writer-skill](https://github.com/kshanxs/book-writer-skill) · [novelops-skill](https://github.com/qiyan233/novelops-skill) · [novel-master](https://github.com/bbroot/novel-master) · [vibe-noveling](https://github.com/TulanCN/vibe-noveling) · [xt-webnovel-writing](https://github.com/xiaotiewinner/xt-webnovel-writing) · [webfiction-write](https://github.com/qingyabailu-git/webfiction-write) · [hardcore-director](https://github.com/jlam00-dev/hardcore-director) · [fanqie-short-story.skill](https://github.com/aby-aby111/fanqie-short-story.skill) · [emma-screenwriting-skills](https://github.com/adoria111/emma-screenwriting-skills) · [novel-flow-one-by-one](https://github.com/ZhangDongyang800/novel-flow-one-by-one) · [general-novel-skill](https://github.com/xiaoyuCR7/general-novel-skill) · [ai-manga-drama](https://github.com/liuxiao20051106-prog/ai-manga-drama) · [silver-novel-skills](https://github.com/jialanhu0915/silver-novel-skills) · [long-novelist-skill](https://github.com/tianshiemo7/long-novelist-skill) · [human-novel-writer](https://github.com/huahuakandaima/human-novel-writer) · [wangwen-writing-skill-kit](https://github.com/hyi1233/wangwen-writing-skill-kit) · [opencreator-novel](https://github.com/xwcai999/opencreator-novel) · [novel-assistant-skill](https://github.com/duiniwukenaihe/novel-assistant-skill) · [openwriting-skills](https://github.com/VanGong1999/openwriting-skills) · [plotrail](https://github.com/waylean/plotrail) · [wangwenwrite-skill](https://github.com/Thatgfsj-easyRep/wangwenwrite-skill) · [novel-writer-skill](https://github.com/liuxiao20051106-prog/novel-writer-skill) · [novel-writing-skill](https://github.com/cnskycn/novel-writing-skill) · [chinese-novelist-skill](https://github.com/lvyu-cmd/chinese-novelist-skill) · [fanqie-xiaoshuo-skill](https://github.com/soultt/fanqie-xiaoshuo-skill) · [ai-short-drama](https://github.com/ChinaYouShen/ai-short-drama) · [Creative-writing-skill](https://github.com/xbraindance/Creative-writing-skill) · [novel-craft](https://github.com/chaserr/novel-craft) · [web-novel-writing-skill](https://github.com/XINGANLIU/web-novel-writing-skill) · [novelist-skill](https://github.com/chanceline-max/novelist-skill) · [novel-webfiction](https://github.com/zlbigger/novel-webfiction) · [open-novel-fanqie](https://github.com/kongxcer555/open-novel-fanqie) · [web-novel-master](https://github.com/tinylion1024/web-novel-master) · [AutoWriter](https://github.com/sinfiny/AutoWriter) · [inkbone](https://github.com/blankym/inkbone) · [novel-craft](https://github.com/dongyanyuxuana/novel-craft) · [novel-engine](https://github.com/jiangying3222880/novel-engine)

**正文 · 续写**（125）

- 专项（54）：[manju-laoli-skill](https://github.com/lixiaoxiao9888-create/manju-laoli-skill) · [Seedance2-Storyboard-Generator](https://github.com/liangdabiao/Seedance2-Storyboard-Generator) · [shanyin-screenwriting-master](https://github.com/Shanyin-ai/shanyin-screenwriting-master) · [ai-manju-skills](https://github.com/zhanghao123vip/ai-manju-skills) · [seedance-2-5-video-director](https://github.com/liyue-aigc/seedance-2-5-video-director) · [XiaoLuo-AI-Drama-Skill](https://github.com/zhurui0523/XiaoLuo-AI-Drama-Skill) · [OnlyShot](https://github.com/A-cat-with-carrots/OnlyShot) · [Micro-Drama-Skills](https://github.com/zhaihao118/Micro-Drama-Skills) · [muse-video-skill](https://github.com/LuoJiangYong/muse-video-skill) · [seedance-storyboard-generator-realman](https://github.com/liangdabiao/seedance-storyboard-generator-realman) · [smy-seedance-storyboard](https://github.com/liangdabiao/smy-seedance-storyboard) · [novel-writing-framework](https://github.com/LAY-lgtm/novel-writing-framework) · [workrally](https://github.com/Tencent/workrally) · [short-drama-production](https://github.com/suihe1/short-drama-production) · [qisi-video-remix](https://github.com/wyuzhi/qisi-video-remix) · [film-studio-skills](https://github.com/machina-exm/film-studio-skills) · [chinese-erotic-fiction-writing](https://github.com/xWebt/chinese-erotic-fiction-writing) · [ai-short-drama-skill](https://github.com/xixihhhh/ai-short-drama-skill) · [fight-video-create-skill](https://github.com/qualsenWeb/fight-video-create-skill) · [short-drama-skills](https://github.com/YvonneMovingon/short-drama-skills) · [novel-to-manju](https://github.com/senmanx/novel-to-manju) · [acheng-director-skill](https://github.com/AharaOoO/acheng-director-skill) · [su-ai-short-drama](https://github.com/doublesq97-ui/su-ai-short-drama) · [qianqianwriting](https://github.com/catyiqian/qianqianwriting) · [novel-writing](https://github.com/wgwtest/novel-writing) · [ai-short-drama](https://github.com/oiuv/ai-short-drama) · [xin-skills](https://github.com/oscar-wang-xin/xin-skills) · [lengdu](https://github.com/asass-11/lengdu) · [jingju-skills](https://github.com/jxshow/jingju-skills) · [open-source-video-gen-skill](https://github.com/mini-yifan/open-source-video-gen-skill) · [interactive-fiction-skill](https://github.com/Treasure-hub-agent/interactive-fiction-skill) · [short-drama-director](https://github.com/UncleWang2088/short-drama-director) · [ManjuForge](https://github.com/mengxiujie/ManjuForge) · [velvet-ascent-skill](https://github.com/ruijayfeng/velvet-ascent-skill) · [spark-video](https://github.com/JohnKeating1997/spark-video) · [wenfeng-skill](https://github.com/XTmingyue/wenfeng-skill) · [5min-drama-contest](https://github.com/SoloEnt-AI/5min-drama-contest) · [sun-yuchen-writing](https://github.com/AAAAAAAJ/sun-yuchen-writing) · [write-chinese-long-screenplay](https://github.com/mudden2380078550-creator/write-chinese-long-screenplay) · [vision_art_creator](https://github.com/ilkaydemiralay/vision_art_creator) · [fictional-erotica](https://github.com/rs-skills-lab/fictional-erotica) · [write-screenplay-skill](https://github.com/egguy886/write-screenplay-skill) · [chinese-epic-scene-director](https://github.com/zhouwei713/chinese-epic-scene-director) · [novel-to-short-drama-skill](https://github.com/wwaa34682-lab/novel-to-short-drama-skill) · [inkcraft-writing-skills](https://github.com/Fei2411/inkcraft-writing-skills) · [ai-short-drama-from-zero](https://github.com/sanxsnr/ai-short-drama-from-zero) · [kunka-screenwriting-master](https://github.com/geslie1/kunka-screenwriting-master) · [horror-weird-fiction-skill](https://github.com/EnderRomantice/horror-weird-fiction-skill) · [gushi-skill](https://github.com/pipivv/gushi-skill) · [AI-DaLiu](https://github.com/Wanludrame/AI-DaLiu) · [character-card-fiction-workflow-skill](https://github.com/shigehaomingzi1/character-card-fiction-workflow-skill) · [galforge](https://github.com/lyra-planet/galforge) · [jiamama-bedtime-story-skill](https://github.com/leonluo2008-ops/jiamama-bedtime-story-skill) · [hongguo-shortdrama-screenwriting](https://github.com/zhu5859243-free/hongguo-shortdrama-screenwriting)
- 综合（71）：[inkos](https://github.com/Narcooo/inkos) · [oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) · [webnovel-writer](https://github.com/lingfengQAQ/webnovel-writer) · [shuohao-skills](https://github.com/eternityspring/shuohao-skills) · [chinese-novelist-skill](https://github.com/PenglongHuang/chinese-novelist-skill) · [drama-skills](https://github.com/zenstory-ai/drama-skills) · [screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills) · [Chinese-WebNovel-Skill](https://github.com/Tomsawyerhu/Chinese-WebNovel-Skill) · [awesome-novel-agent](https://github.com/modoojunko/awesome-novel-agent) · [oh-story-dsh](https://github.com/zenstory-ai/oh-story-dsh) · [short-drama-factory](https://github.com/lixiaoxiao9888-create/short-drama-factory) · [creative-writing-skills](https://github.com/haowjy/creative-writing-skills) · [story-skills](https://github.com/danjdewhurst/story-skills) · [Lorn.NovelWriteSkills](https://github.com/lornshrimp/Lorn.NovelWriteSkills) · [sumeru](https://github.com/xindoo/sumeru) · [webnovel-writer-opencode](https://github.com/lujih/webnovel-writer-opencode) · [bookflow-skill](https://github.com/LanyXiaosheng/bookflow-skill) · [agent-skills](https://github.com/jwynia/agent-skills) · [Distilled-Novel-Toolbox](https://github.com/dama-cyber/Distilled-Novel-Toolbox) · [chinese-webnovel-skills](https://github.com/tance-mang/chinese-webnovel-skills) · [awesome-novel-studio](https://github.com/MJbae/awesome-novel-studio) · [tianming-skill](https://github.com/zy-zmc/tianming-skill) · [novel-harness](https://github.com/manhai934/novel-harness) · [ani-book-skill](https://github.com/ExplosiveCoderflome/ani-book-skill) · [long-novel-writer](https://github.com/jiaw-Zh/long-novel-writer) · [fanqie-novel-skill](https://github.com/304769384-png/fanqie-novel-skill) · [ai-short-drama](https://github.com/Hao0321/ai-short-drama) · [axu-novel](https://github.com/asass-11/axu-novel) · [oh-story-claudecode](https://github.com/qin1473692580-ux/oh-story-claudecode) · [ai-fiction-writer](https://github.com/Wooooooooood/ai-fiction-writer) · [dreampowers](https://github.com/skyfiredao/dreampowers) · [chinese-longnovel-skill](https://github.com/xiaofeng-928/chinese-longnovel-skill) · [DaisyWriter](https://github.com/ricky-theseus/DaisyWriter) · [ultimate-novel-creation-skill](https://github.com/Fly143/ultimate-novel-creation-skill) · [book-writer-skill](https://github.com/kshanxs/book-writer-skill) · [novelops-skill](https://github.com/qiyan233/novelops-skill) · [novel-master](https://github.com/bbroot/novel-master) · [vibe-noveling](https://github.com/TulanCN/vibe-noveling) · [xt-webnovel-writing](https://github.com/xiaotiewinner/xt-webnovel-writing) · [webfiction-write](https://github.com/qingyabailu-git/webfiction-write) · [hardcore-director](https://github.com/jlam00-dev/hardcore-director) · [fanqie-short-story.skill](https://github.com/aby-aby111/fanqie-short-story.skill) · [emma-screenwriting-skills](https://github.com/adoria111/emma-screenwriting-skills) · [novel-flow-one-by-one](https://github.com/ZhangDongyang800/novel-flow-one-by-one) · [general-novel-skill](https://github.com/xiaoyuCR7/general-novel-skill) · [ai-manga-drama](https://github.com/liuxiao20051106-prog/ai-manga-drama) · [silver-novel-skills](https://github.com/jialanhu0915/silver-novel-skills) · [long-novelist-skill](https://github.com/tianshiemo7/long-novelist-skill) · [human-novel-writer](https://github.com/huahuakandaima/human-novel-writer) · [wangwen-writing-skill-kit](https://github.com/hyi1233/wangwen-writing-skill-kit) · [opencreator-novel](https://github.com/xwcai999/opencreator-novel) · [novel-assistant-skill](https://github.com/duiniwukenaihe/novel-assistant-skill) · [openwriting-skills](https://github.com/VanGong1999/openwriting-skills) · [plotrail](https://github.com/waylean/plotrail) · [wangwenwrite-skill](https://github.com/Thatgfsj-easyRep/wangwenwrite-skill) · [novel-writer-skill](https://github.com/liuxiao20051106-prog/novel-writer-skill) · [novel-writing-skill](https://github.com/cnskycn/novel-writing-skill) · [chinese-novelist-skill](https://github.com/lvyu-cmd/chinese-novelist-skill) · [fanqie-xiaoshuo-skill](https://github.com/soultt/fanqie-xiaoshuo-skill) · [ai-short-drama](https://github.com/ChinaYouShen/ai-short-drama) · [Creative-writing-skill](https://github.com/xbraindance/Creative-writing-skill) · [novel-craft](https://github.com/chaserr/novel-craft) · [web-novel-writing-skill](https://github.com/XINGANLIU/web-novel-writing-skill) · [novelist-skill](https://github.com/chanceline-max/novelist-skill) · [novel-webfiction](https://github.com/zlbigger/novel-webfiction) · [open-novel-fanqie](https://github.com/kongxcer555/open-novel-fanqie) · [web-novel-master](https://github.com/tinylion1024/web-novel-master) · [AutoWriter](https://github.com/sinfiny/AutoWriter) · [inkbone](https://github.com/blankym/inkbone) · [novel-craft](https://github.com/dongyanyuxuana/novel-craft) · [novel-engine](https://github.com/jiangying3222880/novel-engine)

**长篇记忆 · 一致性（防吃书、防 OOC）**（49）

- 专项（3）：[velvet-ascent-skill](https://github.com/ruijayfeng/velvet-ascent-skill) · [novel-project-strategy](https://github.com/wgwtest/novel-project-strategy) · [novel-bug-checker](https://github.com/bbroot/novel-bug-checker)
- 综合（46）：[inkos](https://github.com/Narcooo/inkos) · [webnovel-writer](https://github.com/lingfengQAQ/webnovel-writer) · [chinese-novelist-skill](https://github.com/PenglongHuang/chinese-novelist-skill) · [Chinese-WebNovel-Skill](https://github.com/Tomsawyerhu/Chinese-WebNovel-Skill) · [creative-writing-skills](https://github.com/haowjy/creative-writing-skills) · [story-skills](https://github.com/danjdewhurst/story-skills) · [sumeru](https://github.com/xindoo/sumeru) · [webnovel-writer-opencode](https://github.com/lujih/webnovel-writer-opencode) · [chinese-webnovel-skills](https://github.com/tance-mang/chinese-webnovel-skills) · [tianming-skill](https://github.com/zy-zmc/tianming-skill) · [novel-harness](https://github.com/manhai934/novel-harness) · [ani-book-skill](https://github.com/ExplosiveCoderflome/ani-book-skill) · [long-novel-writer](https://github.com/jiaw-Zh/long-novel-writer) · [fanqie-novel-skill](https://github.com/304769384-png/fanqie-novel-skill) · [axu-novel](https://github.com/asass-11/axu-novel) · [oh-story-claudecode](https://github.com/qin1473692580-ux/oh-story-claudecode) · [ai-fiction-writer](https://github.com/Wooooooooood/ai-fiction-writer) · [dreampowers](https://github.com/skyfiredao/dreampowers) · [chinese-longnovel-skill](https://github.com/xiaofeng-928/chinese-longnovel-skill) · [DaisyWriter](https://github.com/ricky-theseus/DaisyWriter) · [ultimate-novel-creation-skill](https://github.com/Fly143/ultimate-novel-creation-skill) · [book-writer-skill](https://github.com/kshanxs/book-writer-skill) · [novelops-skill](https://github.com/qiyan233/novelops-skill) · [novel-master](https://github.com/bbroot/novel-master) · [vibe-noveling](https://github.com/TulanCN/vibe-noveling) · [xt-webnovel-writing](https://github.com/xiaotiewinner/xt-webnovel-writing) · [webfiction-write](https://github.com/qingyabailu-git/webfiction-write) · [novel-flow-one-by-one](https://github.com/ZhangDongyang800/novel-flow-one-by-one) · [general-novel-skill](https://github.com/xiaoyuCR7/general-novel-skill) · [long-novelist-skill](https://github.com/tianshiemo7/long-novelist-skill) · [human-novel-writer](https://github.com/huahuakandaima/human-novel-writer) · [opencreator-novel](https://github.com/xwcai999/opencreator-novel) · [novel-assistant-skill](https://github.com/duiniwukenaihe/novel-assistant-skill) · [plotrail](https://github.com/waylean/plotrail) · [novel-writer-skill](https://github.com/liuxiao20051106-prog/novel-writer-skill) · [novel-writing-skill](https://github.com/cnskycn/novel-writing-skill) · [chinese-novelist-skill](https://github.com/lvyu-cmd/chinese-novelist-skill) · [novel-craft](https://github.com/chaserr/novel-craft) · [web-novel-writing-skill](https://github.com/XINGANLIU/web-novel-writing-skill) · [novelist-skill](https://github.com/chanceline-max/novelist-skill) · [novel-webfiction](https://github.com/zlbigger/novel-webfiction) · [open-novel-fanqie](https://github.com/kongxcer555/open-novel-fanqie) · [web-novel-master](https://github.com/tinylion1024/web-novel-master) · [inkbone](https://github.com/blankym/inkbone) · [novel-craft](https://github.com/dongyanyuxuana/novel-craft) · [novel-engine](https://github.com/jiangying3222880/novel-engine)

**审稿 · 润色 · 去 AI 味**（125）

- 专项（61）：[humanizer](https://github.com/blader/humanizer) · [Humanizer-zh](https://github.com/op7418/Humanizer-zh) · [stop-slop](https://github.com/hardikpandya/stop-slop) · [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) · [human-writing](https://github.com/KKKKhazix/human-writing) · [sepia](https://github.com/Nanako0129/sepia) · [manju-laoli-skill](https://github.com/lixiaoxiao9888-create/manju-laoli-skill) · [shuorenhua](https://github.com/MrGeDiao/shuorenhua) · [speak-human-tw](https://github.com/Raymondhou0917/speak-human-tw) · [De-AI-Prompt-Enhancer-Writer-Booster-SKILL](https://github.com/OUBIGFA/De-AI-Prompt-Enhancer-Writer-Booster-SKILL) · [seedance-2-5-video-director](https://github.com/liyue-aigc/seedance-2-5-video-director) · [qu-ai-wei](https://github.com/LifelongLazyLearner/qu-ai-wei) · [muse-video-skill](https://github.com/LuoJiangYong/muse-video-skill) · [novel-writing-framework](https://github.com/LAY-lgtm/novel-writing-framework) · [humanizer-zh-next](https://github.com/Hyacehila/humanizer-zh-next) · [humanize-text-skill](https://github.com/lynote-ai/humanize-text-skill) · [chinese-erotic-fiction-writing](https://github.com/xWebt/chinese-erotic-fiction-writing) · [anti-vibe-writing](https://github.com/weijt606/anti-vibe-writing) · [ai-short-drama-skill](https://github.com/xixihhhh/ai-short-drama-skill) · [screenwriter-skill](https://github.com/Vi7QY/screenwriter-skill) · [short-drama-skills](https://github.com/YvonneMovingon/short-drama-skills) · [zh-humanizer-literary](https://github.com/mengke-wang/zh-humanizer-literary) · [acheng-director-skill](https://github.com/AharaOoO/acheng-director-skill) · [qu-ai-wei](https://github.com/baibanbao/qu-ai-wei) · [de-ai-tone](https://github.com/allenloves/de-ai-tone) · [tramstop-skill](https://github.com/alchaincyf/tramstop-skill) · [novel-writing](https://github.com/wgwtest/novel-writing) · [lengdu](https://github.com/asass-11/lengdu) · [short-drama-director](https://github.com/UncleWang2088/short-drama-director) · [ManjuForge](https://github.com/mengxiujie/ManjuForge) · [novel-humanize](https://github.com/qi531416/novel-humanize) · [spark-video](https://github.com/JohnKeating1997/spark-video) · [formosa-humanizer](https://github.com/nagameTW/formosa-humanizer) · [sun-yuchen-writing](https://github.com/AAAAAAAJ/sun-yuchen-writing) · [ai-comic-drama-director-skills](https://github.com/djyy1031/ai-comic-drama-director-skills) · [vision_art_creator](https://github.com/ilkaydemiralay/vision_art_creator) · [zu-article-polisher-skill](https://github.com/wwenj/zu-article-polisher-skill) · [natural-writing-skill](https://github.com/yyx20202020/natural-writing-skill) · [chinese-grammar-proofreader](https://github.com/orange4664/chinese-grammar-proofreader) · [screenplay-review-checklist](https://github.com/zhlmi/screenplay-review-checklist) · [fictional-erotica](https://github.com/rs-skills-lab/fictional-erotica) · [writing-skills](https://github.com/Calliope-Editor/writing-skills) · [novel-to-short-drama-skill](https://github.com/wwaa34682-lab/novel-to-short-drama-skill) · [fiction-humanizer-zh](https://github.com/deedeekong07-alt/fiction-humanizer-zh) · [sloptrim-zh](https://github.com/ismilewolf-eng/sloptrim-zh) · [writing-skills.TW](https://github.com/aeopress/writing-skills.TW) · [zh-tw-humanizer](https://github.com/acchuang/zh-tw-humanizer) · [inkcraft-writing-skills](https://github.com/Fei2411/inkcraft-writing-skills) · [de-ai-router](https://github.com/YuliangXiu/de-ai-router) · [mohen](https://github.com/cxzxx783/mohen) · [kunka-screenwriting-master](https://github.com/geslie1/kunka-screenwriting-master) · [claude-screenwriting](https://github.com/e06084/claude-screenwriting) · [huoren-write](https://github.com/laoguo2025/huoren-write) · [dsh-humanizer-zh](https://github.com/LeonRoxie/dsh-humanizer-zh) · [chinese-de-ai-writing](https://github.com/tangwenwen-md/chinese-de-ai-writing) · [human-tone-writing](https://github.com/betterwu7889/human-tone-writing) · [xiaoci-skill](https://github.com/evoworkAI/xiaoci-skill) · [humanize-chinese-writing](https://github.com/fy-agent/humanize-chinese-writing) · [open-writing-skill](https://github.com/realchendahuang/open-writing-skill) · [novel-bug-checker](https://github.com/bbroot/novel-bug-checker) · [novel-to-webnovel](https://github.com/aimerfeng/novel-to-webnovel)
- 综合（64）：[inkos](https://github.com/Narcooo/inkos) · [oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) · [webnovel-writer](https://github.com/lingfengQAQ/webnovel-writer) · [chinese-novelist-skill](https://github.com/PenglongHuang/chinese-novelist-skill) · [drama-skills](https://github.com/zenstory-ai/drama-skills) · [screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills) · [Chinese-WebNovel-Skill](https://github.com/Tomsawyerhu/Chinese-WebNovel-Skill) · [oh-story-dsh](https://github.com/zenstory-ai/oh-story-dsh) · [short-drama-factory](https://github.com/lixiaoxiao9888-create/short-drama-factory) · [creative-writing-skills](https://github.com/haowjy/creative-writing-skills) · [story-skills](https://github.com/danjdewhurst/story-skills) · [Lorn.NovelWriteSkills](https://github.com/lornshrimp/Lorn.NovelWriteSkills) · [sumeru](https://github.com/xindoo/sumeru) · [webnovel-writer-opencode](https://github.com/lujih/webnovel-writer-opencode) · [bookflow-skill](https://github.com/LanyXiaosheng/bookflow-skill) · [agent-skills](https://github.com/jwynia/agent-skills) · [Distilled-Novel-Toolbox](https://github.com/dama-cyber/Distilled-Novel-Toolbox) · [chinese-webnovel-skills](https://github.com/tance-mang/chinese-webnovel-skills) · [awesome-novel-studio](https://github.com/MJbae/awesome-novel-studio) · [novel-harness](https://github.com/manhai934/novel-harness) · [ani-book-skill](https://github.com/ExplosiveCoderflome/ani-book-skill) · [fanqie-novel-skill](https://github.com/304769384-png/fanqie-novel-skill) · [ai-short-drama](https://github.com/Hao0321/ai-short-drama) · [axu-novel](https://github.com/asass-11/axu-novel) · [oh-story-claudecode](https://github.com/qin1473692580-ux/oh-story-claudecode) · [ai-fiction-writer](https://github.com/Wooooooooood/ai-fiction-writer) · [dreampowers](https://github.com/skyfiredao/dreampowers) · [chinese-longnovel-skill](https://github.com/xiaofeng-928/chinese-longnovel-skill) · [DaisyWriter](https://github.com/ricky-theseus/DaisyWriter) · [ultimate-novel-creation-skill](https://github.com/Fly143/ultimate-novel-creation-skill) · [book-writer-skill](https://github.com/kshanxs/book-writer-skill) · [novelops-skill](https://github.com/qiyan233/novelops-skill) · [novel-master](https://github.com/bbroot/novel-master) · [vibe-noveling](https://github.com/TulanCN/vibe-noveling) · [xt-webnovel-writing](https://github.com/xiaotiewinner/xt-webnovel-writing) · [webfiction-write](https://github.com/qingyabailu-git/webfiction-write) · [hardcore-director](https://github.com/jlam00-dev/hardcore-director) · [emma-screenwriting-skills](https://github.com/adoria111/emma-screenwriting-skills) · [novel-flow-one-by-one](https://github.com/ZhangDongyang800/novel-flow-one-by-one) · [general-novel-skill](https://github.com/xiaoyuCR7/general-novel-skill) · [ai-manga-drama](https://github.com/liuxiao20051106-prog/ai-manga-drama) · [silver-novel-skills](https://github.com/jialanhu0915/silver-novel-skills) · [human-novel-writer](https://github.com/huahuakandaima/human-novel-writer) · [wangwen-writing-skill-kit](https://github.com/hyi1233/wangwen-writing-skill-kit) · [opencreator-novel](https://github.com/xwcai999/opencreator-novel) · [novel-assistant-skill](https://github.com/duiniwukenaihe/novel-assistant-skill) · [openwriting-skills](https://github.com/VanGong1999/openwriting-skills) · [plotrail](https://github.com/waylean/plotrail) · [wangwenwrite-skill](https://github.com/Thatgfsj-easyRep/wangwenwrite-skill) · [novel-writer-skill](https://github.com/liuxiao20051106-prog/novel-writer-skill) · [novel-writing-skill](https://github.com/cnskycn/novel-writing-skill) · [chinese-novelist-skill](https://github.com/lvyu-cmd/chinese-novelist-skill) · [fanqie-xiaoshuo-skill](https://github.com/soultt/fanqie-xiaoshuo-skill) · [ai-short-drama](https://github.com/ChinaYouShen/ai-short-drama) · [Creative-writing-skill](https://github.com/xbraindance/Creative-writing-skill) · [novel-craft](https://github.com/chaserr/novel-craft) · [web-novel-writing-skill](https://github.com/XINGANLIU/web-novel-writing-skill) · [novelist-skill](https://github.com/chanceline-max/novelist-skill) · [open-novel-fanqie](https://github.com/kongxcer555/open-novel-fanqie) · [web-novel-master](https://github.com/tinylion1024/web-novel-master) · [AutoWriter](https://github.com/sinfiny/AutoWriter) · [inkbone](https://github.com/blankym/inkbone) · [novel-craft](https://github.com/dongyanyuxuana/novel-craft) · [novel-engine](https://github.com/jiangying3222880/novel-engine)

**书名 · 简介 · 封面**（17）

- 综合（17）：[oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) · [oh-story-dsh](https://github.com/zenstory-ai/oh-story-dsh) · [Lorn.NovelWriteSkills](https://github.com/lornshrimp/Lorn.NovelWriteSkills) · [chinese-webnovel-skills](https://github.com/tance-mang/chinese-webnovel-skills) · [oh-story-claudecode](https://github.com/qin1473692580-ux/oh-story-claudecode) · [DaisyWriter](https://github.com/ricky-theseus/DaisyWriter) · [ultimate-novel-creation-skill](https://github.com/Fly143/ultimate-novel-creation-skill) · [book-writer-skill](https://github.com/kshanxs/book-writer-skill) · [xt-webnovel-writing](https://github.com/xiaotiewinner/xt-webnovel-writing) · [fanqie-short-story.skill](https://github.com/aby-aby111/fanqie-short-story.skill) · [general-novel-skill](https://github.com/xiaoyuCR7/general-novel-skill) · [human-novel-writer](https://github.com/huahuakandaima/human-novel-writer) · [wangwen-writing-skill-kit](https://github.com/hyi1233/wangwen-writing-skill-kit) · [opencreator-novel](https://github.com/xwcai999/opencreator-novel) · [wangwenwrite-skill](https://github.com/Thatgfsj-easyRep/wangwenwrite-skill) · [open-novel-fanqie](https://github.com/kongxcer555/open-novel-fanqie) · [web-novel-master](https://github.com/tinylion1024/web-novel-master)

**发布 · 多平台分发**（6）

- 专项（2）：[fanqie-publisher-skill](https://github.com/amm10090/fanqie-publisher-skill) · [auto-fanqie](https://github.com/Kirby980/auto-fanqie)
- 综合（4）：[Lorn.NovelWriteSkills](https://github.com/lornshrimp/Lorn.NovelWriteSkills) · [webnovel-writer-opencode](https://github.com/lujih/webnovel-writer-opencode) · [oh-story-claudecode](https://github.com/qin1473692580-ux/oh-story-claudecode) · [DaisyWriter](https://github.com/ricky-theseus/DaisyWriter)

**翻译 · 本地化**（15）

- 专项（15）：[AiNiee](https://github.com/NEKOparapa/AiNiee) · [GalTransl](https://github.com/GalTransl/GalTransl) · [ainiee-translate-skill](https://github.com/xuanji86/ainiee-translate-skill) · [chuanban-jp-novel-translator](https://github.com/Anarcadia/chuanban-jp-novel-translator) · [codex-visual-novel-translation](https://github.com/9029kazuki/codex-visual-novel-translation) · [glossary-review-skill](https://github.com/oodadoudou/glossary-review-skill) · [web-novel-library](https://github.com/Cheng-cheng9669/web-novel-library) · [renpy-translate](https://github.com/loggg4823-create/renpy-translate) · [galgame-skill](https://github.com/waw1w1/galgame-skill) · [translate-novel](https://github.com/yqrsmion/translate-novel) · [novel-localization](https://github.com/tinrin-kiri/novel-localization) · [zh-vi-novel-translation](https://github.com/duongmkqn005-ai/zh-vi-novel-translation) · [novel-convert-agent](https://github.com/NguyenVi07/novel-convert-agent) · [jp-ln-ocr-epub-skill](https://github.com/Katiros/jp-ln-ocr-epub-skill) · [novel-translate](https://github.com/MarkfuGod/novel-translate)

**改编（小说 → 剧本 / 漫画 / 游戏 / 互动）**（30）

- 专项（21）：[Seedance2-Storyboard-Generator](https://github.com/liangdabiao/Seedance2-Storyboard-Generator) · [novel-to-game](https://github.com/zenstory-ai/novel-to-game) · [XiaoLuo-AI-Drama-Skill](https://github.com/zhurui0523/XiaoLuo-AI-Drama-Skill) · [infinite-creation](https://github.com/SwotAtmk/infinite-creation) · [smy-seedance-storyboard](https://github.com/liangdabiao/smy-seedance-storyboard) · [short-drama-production](https://github.com/suihe1/short-drama-production) · [qisi-video-remix](https://github.com/wyuzhi/qisi-video-remix) · [narrative-to-screen-reader](https://github.com/zhlmi/narrative-to-screen-reader) · [ai-short-drama-skill](https://github.com/xixihhhh/ai-short-drama-skill) · [short-drama-skills](https://github.com/YvonneMovingon/short-drama-skills) · [novel-to-manju](https://github.com/senmanx/novel-to-manju) · [novel_to_comic](https://github.com/aiskyhub/novel_to_comic) · [novel-to-ai-short-drama-skill](https://github.com/muxia0396/novel-to-ai-short-drama-skill) · [codex-novel-to-comic-studio](https://github.com/lhfer/codex-novel-to-comic-studio) · [soul-killer](https://github.com/Xeonice/soul-killer) · [Comfy-H3-Director](https://github.com/MIKA6941/Comfy-H3-Director) · [ai-comic-drama-director-skills](https://github.com/djyy1031/ai-comic-drama-director-skills) · [fanfic-roleplay-design](https://github.com/unknowlei/fanfic-roleplay-design) · [write-screenplay-skill](https://github.com/egguy886/write-screenplay-skill) · [interactive-novel](https://github.com/din1919/interactive-novel) · [codex-noval-2-manga](https://github.com/FA-T-T/codex-noval-2-manga)
- 综合（9）：[inkos](https://github.com/Narcooo/inkos) · [shuohao-skills](https://github.com/eternityspring/shuohao-skills) · [drama-skills](https://github.com/zenstory-ai/drama-skills) · [screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills) · [oh-story-dsh](https://github.com/zenstory-ai/oh-story-dsh) · [short-drama-factory](https://github.com/lixiaoxiao9888-create/short-drama-factory) · [screen-creative-skills](https://github.com/VanGong1999/screen-creative-skills) · [emma-screenwriting-skills](https://github.com/adoria111/emma-screenwriting-skills) · [ai-short-drama](https://github.com/ChinaYouShen/ai-short-drama)

<a id="by-sites"></a>
## 按投稿平台查找

仓库说明里明确提到针对的平台（按星数排序）。

**起点**（17）：[Yuedu](https://github.com/XIU2/Yuedu) · [oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) · [work_crawler](https://github.com/kanasimi/work_crawler) · [novel-downloader](https://github.com/404-novel-project/novel-downloader) · [go-novel-dl](https://github.com/guohuiyuan/go-novel-dl) · [novel-writing-framework](https://github.com/LAY-lgtm/novel-writing-framework) · [Lorn.NovelWriteSkills](https://github.com/lornshrimp/Lorn.NovelWriteSkills) · [sumeru](https://github.com/xindoo/sumeru) · [Distilled-Novel-Toolbox](https://github.com/dama-cyber/Distilled-Novel-Toolbox) · [chinese-webnovel-skills](https://github.com/tance-mang/chinese-webnovel-skills) · [DaisyWriter](https://github.com/ricky-theseus/DaisyWriter) · [webfiction-write](https://github.com/qingyabailu-git/webfiction-write) · [general-novel-skill](https://github.com/xiaoyuCR7/general-novel-skill) · [fiction-humanizer-zh](https://github.com/deedeekong07-alt/fiction-humanizer-zh) · [wangwenwrite-skill](https://github.com/Thatgfsj-easyRep/wangwenwrite-skill) · [web-novel-master](https://github.com/tinylion1024/web-novel-master) · [inkbone](https://github.com/blankym/inkbone)

**番茄**（37）：[Yuedu](https://github.com/XIU2/Yuedu) · [oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) · [Tomato-Novel-Downloader](https://github.com/zhongbai2333/Tomato-Novel-Downloader) · [fanqienovel-downloader](https://github.com/ying-ck/fanqienovel-downloader) · [novel-downloader](https://github.com/404-novel-project/novel-downloader) · [go-novel-dl](https://github.com/guohuiyuan/go-novel-dl) · [novel-writing-framework](https://github.com/LAY-lgtm/novel-writing-framework) · [Lorn.NovelWriteSkills](https://github.com/lornshrimp/Lorn.NovelWriteSkills) · [sumeru](https://github.com/xindoo/sumeru) · [webnovel-writer-opencode](https://github.com/lujih/webnovel-writer-opencode) · [bookflow-skill](https://github.com/LanyXiaosheng/bookflow-skill) · [Distilled-Novel-Toolbox](https://github.com/dama-cyber/Distilled-Novel-Toolbox) · [chinese-webnovel-skills](https://github.com/tance-mang/chinese-webnovel-skills) · [FanqieNovelDownloader](https://github.com/rainyautumn1/FanqieNovelDownloader) · [fanqie-novel-skill](https://github.com/304769384-png/fanqie-novel-skill) · [oh-story-claudecode](https://github.com/qin1473692580-ux/oh-story-claudecode) · [DaisyWriter](https://github.com/ricky-theseus/DaisyWriter) · [mcp-server-fanqie](https://github.com/fysh1010/mcp-server-fanqie) · [fanqie-radar](https://github.com/WindXRan/fanqie-radar) · [webfiction-write](https://github.com/qingyabailu-git/webfiction-write) · [fanqie-publisher-skill](https://github.com/amm10090/fanqie-publisher-skill) · [fanqie-short-story.skill](https://github.com/aby-aby111/fanqie-short-story.skill) · [general-novel-skill](https://github.com/xiaoyuCR7/general-novel-skill) · [fiction-humanizer-zh](https://github.com/deedeekong07-alt/fiction-humanizer-zh) · [human-novel-writer](https://github.com/huahuakandaima/human-novel-writer) · [novelDownloader](https://github.com/nanachi1212/novelDownloader) · [wangwenwrite-skill](https://github.com/Thatgfsj-easyRep/wangwenwrite-skill) · [auto-fanqie](https://github.com/Kirby980/auto-fanqie) · [FXdownloader](https://github.com/halei0v0/FXdownloader) · [FanqieCLI](https://github.com/addallno/FanqieCLI) · [fanqie-xiaoshuo-skill](https://github.com/soultt/fanqie-xiaoshuo-skill) · [novel-downloader](https://github.com/George01230123/novel-downloader) · [open-novel-fanqie](https://github.com/kongxcer555/open-novel-fanqie) · [web-novel-master](https://github.com/tinylion1024/web-novel-master) · [novel-downloader](https://github.com/YUKI0104/novel-downloader) · [inkbone](https://github.com/blankym/inkbone) · [fanqie-novel-downloader-skill](https://github.com/yunmegnze/fanqie-novel-downloader-skill)

**晋江**（10）：[oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) · [novel-downloader](https://github.com/404-novel-project/novel-downloader) · [sumeru](https://github.com/xindoo/sumeru) · [Distilled-Novel-Toolbox](https://github.com/dama-cyber/Distilled-Novel-Toolbox) · [chinese-webnovel-skills](https://github.com/tance-mang/chinese-webnovel-skills) · [DaisyWriter](https://github.com/ricky-theseus/DaisyWriter) · [jjwxc-downloader](https://github.com/tracywong117/jjwxc-downloader) · [general-novel-skill](https://github.com/xiaoyuCR7/general-novel-skill) · [web-novel-master](https://github.com/tinylion1024/web-novel-master) · [inkbone](https://github.com/blankym/inkbone)

**知乎盐言**（6）：[oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) · [Lorn.NovelWriteSkills](https://github.com/lornshrimp/Lorn.NovelWriteSkills) · [Distilled-Novel-Toolbox](https://github.com/dama-cyber/Distilled-Novel-Toolbox) · [chinese-webnovel-skills](https://github.com/tance-mang/chinese-webnovel-skills) · [DaisyWriter](https://github.com/ricky-theseus/DaisyWriter) · [general-novel-skill](https://github.com/xiaoyuCR7/general-novel-skill)

**七猫**（9）：[novel-downloader](https://github.com/404-novel-project/novel-downloader) · [Lorn.NovelWriteSkills](https://github.com/lornshrimp/Lorn.NovelWriteSkills) · [webnovel-writer-opencode](https://github.com/lujih/webnovel-writer-opencode) · [DaisyWriter](https://github.com/ricky-theseus/DaisyWriter) · [webfiction-write](https://github.com/qingyabailu-git/webfiction-write) · [general-novel-skill](https://github.com/xiaoyuCR7/general-novel-skill) · [fiction-humanizer-zh](https://github.com/deedeekong07-alt/fiction-humanizer-zh) · [novel-downloader](https://github.com/YUKI0104/novel-downloader) · [inkbone](https://github.com/blankym/inkbone)

**Royal Road**（3）：[lightnovel-crawler](https://github.com/lncrawl/lightnovel-crawler) · [chinese-webnovel-skills](https://github.com/tance-mang/chinese-webnovel-skills) · [novel-translate](https://github.com/MarkfuGod/novel-translate)

<a id="resources"></a>
## 相关资源

- [awesome-story-skills](https://github.com/UnderleveledBuilder/awesome-story-skills)：让大模型讲好故事的方法合集，按规划、长篇记忆、多 agent 审稿、去 AI 味等 12 种方法索引，附方法指南；不限网文，也收剧本、跑团和非虚构叙事
- [awesome-short-drama-skills](https://github.com/UnderleveledBuilder/awesome-short-drama-skills)：AI 短剧 · 漫剧 skill 精选，小说改编短剧从这里接着看
- [awesome-social-media-skills](https://github.com/UnderleveledBuilder/awesome-social-media-skills)：自媒体运营 skill 精选，在小红书、公众号、抖音推书和运营作者号看这里
- [anthropics/skills](https://github.com/anthropics/skills)：官方 Agent Skills 仓库，含规范和示例，想自己写 skill 可以从这里看起
- [vercel-labs/skills](https://github.com/vercel-labs/skills)：`npx skills` 安装工具，配套目录 [skills.sh](https://skills.sh)
- [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills)：通用 skill 聚合列表

## 参与贡献

推荐项目可以[提交 issue](../../issues/new?template=submit-skill.yml)，也可以直接改 `data/skills.toml` 发 PR，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。自己写的小说 skill 也欢迎自荐。

<a id="badge"></a>
## 收录徽章

项目已被收录的作者，可以在自己的 README 里加上这个徽章：

[![收录于 Awesome Novel Skills](https://img.shields.io/badge/%E6%94%B6%E5%BD%95%E4%BA%8E-Awesome_Novel_Skills-6f42c1)](https://github.com/UnderleveledBuilder/awesome-novel-skills)

```markdown
[![收录于 Awesome Novel Skills](https://img.shields.io/badge/%E6%94%B6%E5%BD%95%E4%BA%8E-Awesome_Novel_Skills-6f42c1)](https://github.com/UnderleveledBuilder/awesome-novel-skills)
```

## 许可

[CC0 1.0](LICENSE)

---

维护者：X [@UnderleveledDev](https://x.com/UnderleveledDev)
