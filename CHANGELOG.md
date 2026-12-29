# Changelog

本项目使用 [语义化版本](https://semver.org/lang/zh-CN/)。

## [v1.1.10] - 2026-12-29

- Etsy 三个上架技能补充 V2 交接字段：明确 `brand_positioning`、`maker_status`、`cultural_evidence`、`gift_relationships`、`display_after_gifting`、已核实包含物与 claim boundary，避免把采购件误写成自制或把其他 SKU 的包装/示例继承到当前 Listing。
- 新增 `shared/etsy-brand-config.md`，把店铺级 Etsy 品牌/供货/展示边界与通用 skill 方法分层；共享流程与三个技能同步引用，样稿/示例批准不再等同最终 Etsy 定稿。
- `check_listing_package.py` 与对应测试补充 V2 handoff 校验：支持店铺配置版本记录、禁止短语拦截、maker status 约束，以及已含/未含物冲突检查。
- 三个 Etsy skill 现统一按共享解析规则自动发现本地 `shared/*-etsy-brand-config.md`：显式提供且匹配的配置优先，未知店铺、其他店铺或多配置冲突时停止自动套用。

## [v1.1.9] - 2026-11-26

- Instagram 开通图片能力后，店长可按素材顺序预览、排期或发布单图与轮播。

## [v1.1.8] - 2026-11-25

- Instagram 视频排期逐行核验账号、时间和队列表回执；图片轮播保留原格式，交付人工清单。

## [v1.1.7] - 2026-11-20

- 商品目录移除视频链接、制作周期和上线日三项推荐字段，在售视图按状态筛选。

## [v1.1.6] - 2026-11-20

- 商品目录分为总览、刊登详情、店内经营与发货、全部字段；本店商品读取按 Etsy 官方 API 契约执行。

## [v1.1.5] - 2026-11-07

- 默认安装从 18 个技能减为 15 个：移除小红书发布，供应商与发布指标改为按 profile 选用；升级只回收本 bundle 的旧链接，保留用户内容与历史业务表。
- 删除小红书发布技能正文及已失效的开关解封说明，统一退役边界。

## [v1.1.4] - 2026-10-22

- 产品定义按已授权范围开展调研，已授权本代理执行时不再等待转交；仅关键词、仅定价与局部定义不扩成全套研究或完整上架，同一实物可覆盖多个真实用途，已有售价与确认继续沿用。
- 商品图片按任务需要处理标注、裁切、市场和像素目标，移除单标题、固定安全区与2400px的通用硬门槛，保留已确认的更高交付标准、方案与首次主图确认、商品保真及实际文件验收。
- 两份技能补齐依赖降级与Codex/Hermes执行边界；图片规则核对适用类目的素材资格，清理记录只报告实际完成及可验证结果，不承诺消除全部AI痕迹。

## [v1.1.3] - 2026-10-22

- 整理 Listing 标题、Tags 与描述的写作偏好和字段分工：明确近140字符及互补策略的用户适用范围，区分官方限制、建议和未验证的搜索量，避免主观修饰、机械去重或无关礼赠词凑数。
- 个性化文案按文本、下拉和上传类型交付，统一内部资料、HTML 与字段校验；下拉提供标题和选项，不生成填写说明。补齐店铺基座、商品目录及素材池在出稿和授权目录同步中的依赖降级规则。
- 收敛重复规则，明确本地 Codex 与 Hermes 交付边界、最终图片查看记录复用及下载包一致性检查；保留已确认商品内容和业务写入授权边界。
- 为恢复发布CI的依赖审计，将测试工具Vite与Vitest分别更新到7.3.7、4.1.12补丁版并同步锁文件，业务逻辑不变。

## [v1.1.2] - 2026-10-14

- 修复 upload_to_drive 源脚本执行位，直接 rsync 后的隔离软链可执行，新增不经安装器 chmod 的回归测试。
- 图片接入明确画幅枚举、请求/回执/实际文件对照和保真判断：不把授权文字、原件已有印章误判为新增缺陷，不把请求高质量或普通放大说成原生高清。补充隔离修图证据及上游质量/尺寸限制。

## [v1.1.1] - 2026-10-14

- 修复 trend-radar 开发依赖审计：Vitest 升至 4.1.11，移除旧 tinypool 依赖链，source-map-js 更新至 1.2.2；业务代码和测试内容不变。锁文件重装后审计为零已知漏洞，Node 22 下 28 项测试和类型检查通过。

## [v1.1.0] - 2026-10-14

- 完整引入已验证的 Etsy 产品定义、商品图库和上架信息三个技能，保留确认节点与交接形式，适配 Hermes 工具和飞书交付，项目版独立维护（#134）。
- 删除旧图片方案/合成技能及其社媒生图、人工拍摄能力；升级仅回收托管旧链接。商品目录继续负责读取、分析与授权字段同步，文案统一交给新 builder。
- 明确专业流程交付文件例外、缺基座降级、最终图片清理及正式入库边界；清理工具固定到已验证版本。真实 Hermes 图像和飞书运行验收仍需按验收记录完成，静态通过不表示上线验收通过。

## [v1.0.48] - 2026-10-14

- 修正新消息卡「生成回复草稿」与客服技能的授权冲突：点击已授权生成并提交确认卡，不再先发纯文字再问是否提交。未点卡的普通起草请求保留原确认流程，真实发送仍须店主点击「确认发送」；缺必要事实时继续询问。

## [v1.0.47] - 2026-10-12

- `image-synth` 将 `remove-ai-watermarks` 清理与复检设为生图交付前最后一步，聊天预览及入库统一使用 processed 副本；原图保留。清理记录绑定文件 SHA-256，入库复用已验证副本。普通清理不冒充隐形水印或所有 AI 痕迹已去除，失败与无法验证均阻止最终交付。

- 为通过发布 CI，两个脚本目录的测试依赖 Vitest 升至 4.1.11，并更新 source-map-js 修复既有安全审计失败；28 + 20 项 Node 测试及类型检查通过。

## [v1.0.46] - 2026-09-28

- `image-synth` 生图改为调 Hermes 自带的 `image_generate` 工具（GPT Image 2，出图后端 / 凭据 / 每日额度由平台在 profile 配置里统一下发），不再经 `terminal` 调中心后端 `POST /image/generate`。那个独立的中心生图服务（image-gen-service）从上线起一次都没被调用过——店长实际一直走的是 Hermes 自带出图——已于同日下线，契约文档 `references/backend-image-gen-contract.md` 一并删除。失败处理改为转述工具返回的错误原文；`daily_limit_reached` 直接告诉用户明天零点后恢复，不重试。

## [v1.0.45] - 2026-09-28

- `assets-library` 聊天图片规则改为「只有要发布的才入池」：只是交流用的聊天图不存；入池走 `asset-image-token`，平台自动把原图备份进云盘 `社交媒体/`，不要再另传备份。取代 v1.0.44 的「所有聊天图都必须备份」。依赖后端 yanggedianzhang 0.7.32.183。

## [v1.0.44] - 2026-09-28

- `assets-library` 聊天图片硬规则补上平台工具：聊天图备份云盘走 `drive/upload-file` + `assetUrl`（服务端从缓存取图，不再自己下载转 base64）；入素材池直接 `asset-image-token` 一步到位；店主已发图就不许再让店主自己上传。起因：2026-09-28 店长照规则自己 base64 上传被 413，转头让店主把图传到云盘。依赖后端 yanggedianzhang 0.7.32.179。

## [v1.0.43] - 2026-09-13

- Instagram 发布要求插件 0.5.179，包含发布弹窗范围与视频就绪等待修复。

## [v1.0.42] - 2026-09-13

- 新增 `instagram-publish`：单视频 Reels 的服务器任务、预览/授权、排期、幂等查询及不确定结果人工核对说明；依赖配套后端及插件 0.5.178，按租户开通。
- 接入技能安装清单和社媒总控；明确 Instagram 尚未接 Base 自动扫描，不把分享确认但未取到 URL 当成 Base 已发。

## [v1.0.41] - 2026-08-31

- **retired-infra 收拢（#120）**：新增 `shared/retired-infra.md`——退役基础设施唯一真源，每条 = 是什么 / 为什么退役 / 永久边界 / 判据：①旧 Hermes 自动发布 job `d99651079542`（P0 永久退役闸，含「Mac mini 旧 cron paused ≠ 发布停了」反误读）；②旧本地 Pinterest Playwright 工具（`PINTEREST_AUTOPIN_HOME/REPO` 仅迁移排查）；③已退役 `etsy-dm` 端点（旧会话查询 / 回复草稿 / 订单消息发送）。文件头明确「不在范围」清单（兼容期旧变量归 README、存量 COMMERCE_PLATFORM 归 platform-config、封存 ≠ 退役、image-synth `retired/` 是数据目录）。执行点挂指向：social-publisher §P0 闸 + 禁区、pinterest-autopin 铁律 2 / 禁区 ×2、etsy-message-tools、tools-architecture 客户消息行、adapter-registry Playwright 边界——安全关键闸（P0 / 铁律）保留完整守卫原文，仅补指向。
- **失败模式命名文档（#120）**：新增 `docs/failure-modes.md`——六条按名引用的失败模式，全部锚定真实版本：硬编码断言盲区（v1.0.11 引发、v1.0.15 记录并建 CI）、手写汇总矩阵腐化（v1.0.37）、复述失真（v1.0.38）、触发词蒸发（v1.0.39）、文案腔调漂移（v1.0.32）、不可靠观测回写死循环（v1.0.35）；每条带根因 / 对策。收编门槛：至少真实发生一次 + 已有对策，不收推测性模式。PR / review / CHANGELOG 今后可按名引用。

## [v1.0.40] - 2026-08-31

- **抽 interview 原语（#119）**：新增 `shared/interview-primitives.md`——向店主提问收集信息的交互原语唯一真源：两种风格的选用判据（产出是原则 / 策略 → **深挖式**：单问单答、office-hours 节奏、具象优先、提问节制；产出是事实 / 必填字段 → **清点式**：缺必填一次性问全、可一轮多字段、块级回放）+ 共享不变量（避免诱导、不替用户原创、宁缺毋滥 TODO 占位、回放暴露取舍、开场预告）+ 统一 TODO 写法。
- **消费方收敛**：shop-foundation SKILL.md 模式 A 的「四者共同要求」五条交互机制、四份访谈脚本各自的「总原则」重复段改为引用真源（各脚本只留维度结构与领域原则，如「从品牌推导不从平台推导」「线上原文保留英文」）；清点式消费方 listing-catalog `input-checklist.md`、pinterest-autopin `pin-composition.md` §输入清单、image-synth 盘点输入挂引用。复审补回三条迁移时漏掉的原语（office-hours 不照搬产品诊断、先问最容易回答的、事实只核对字段与来源），TODO 占位变体 `待填充` 对齐为 `待沉淀`。不覆盖客服场景（买家是服务对象不是信息源）。

## [v1.0.39] - 2026-08-31

- **description 瘦身至路由信号 + 机检④启用（#118）**：6 个超限 skill 的 frontmatter `description` 瘦身——pinterest-autopin（988→481）、assets-library（821→498）、image-synth（747→473）、orders-customers（703→443）、publish-composer（626→487）、social-publisher（621→467）。口径：身份一句 + 触发词 + 路由边界；删掉机制 / 字段清单 / 后端细节 / 模式内部步骤（那些活在 SKILL.md 正文）。小红书封存口径在 publish-composer / social-publisher 改为指向 §封存协议，orders-customers / image-synth 的小红书 preset 标注随机制细节删除（边界由正文承载）。复审补回三处确属路由信号的用户原话触发词：orders-customers 的地址类问句（「这单寄到哪 / 买家叫什么」等）、pinterest-autopin 的「自动发这几条」、publish-composer 的内容类型 × 平台清单——Hermes 靠这些字面短语路由，不能省。
- **机检④转正**：`validate-frontmatter.py` 的 `--desc-limit` 默认值 = `DESC_LIMIT_DEFAULT = 500`（上限单一真源在脚本常量），CI 裸调用即生效；仓库自测 `test_repo_descriptions_within_ci_limit` 用同一常量（20 例）。验收即票面口径：16 skills 全部 ≤ 500。
- 至此 v1.0.36 规划的「单一真源收敛」三张票（#116 layer 契约化、#117 封存协议去重、#118 description 瘦身）全部落地。

## [v1.0.38] - 2026-08-30

- **封存协议收敛到单一真源（#117）**：协议正文（fail-closed 判据 / 统一话术 / 禁止清单 / 后端 `XHS_PLATFORM_ENABLED` 开关 / 保留物 / 解封指引）整节落进 `shared/platform-config.md` §封存协议——这正是 ADR-0001 预留的位置，本次让「§封存协议」从引用名变成真实章节。social-publisher / publish-composer / xiaohongshu-autopost / shared/preamble / social-adapter-paradigm 等处的**正文级协议复述**改为引用真源；各 ⛔ 闸门与判据落点保留一句话执行守卫（fail-closed 的就地执行细则，如 xiaohongshu ⛔ 总闸的禁止清单），frontmatter `description` 不动（留给 #118 瘦身）。「小红书解封验收清单」双副本去重，唯一副本保留在 `adapter-registry.md`（xiaohongshu-autopost SKILL.md 的平行清单改为指向），清单新增「机检⑤随之退役」步骤防止解封后 CI 悬挂 FAIL。
- **机检⑤启用**：`scripts/validate-frontmatter.py` 新增封存话术指纹白名单——统一话术从 §封存协议 的「统一回复话术」行提取（不硬编码，同版本号从 CHANGELOG 推导的思路），全仓 `.md` 引用必须逐字一致，截断 / 改写即 CI FAIL（CHANGELOG.md 历史记录豁免）。启用当场抓到两处真实漂移：`publishing-queue-contract.md` 与 `publish-composer/references/base-schema.md` 的回复话术缺了「，请等后续版本」半句，已修复对齐。单测扩到 19 例（新增指纹提取 / 逐字一致 / 截断 / 改写 / 豁免等 8 例）。

## [v1.0.37] - 2026-08-30

- **layer 契约化 + frontmatter 机检器（#116）**：`layer` 从「部分 skill 自报」变成机器可校验契约——枚举 `foundation | application | utility-input`（词汇见 `CONTEXT.md`）正式写进 `shared/dependency-protocol.md` 与 README 布局图；social-publisher、logistics-tracking 补 `layer: application`，trend-radar 的 `utility-input` 正名进架构图。
- **删除手写降级大矩阵**：`dependency-protocol.md` 里那张 11×10 的「基座文件降级速查」已 stale（缺 5 列）且与各 skill 自有依赖表双真源，整节删除。降级信息唯一真源 = 各 skill 的「依赖关系」表；缺表的 5 个 skill（business-knowledge、logistics-tracking、publish-composer、social-publisher、trend-radar）已补齐（含按模式的 BLOCK/DEGRADE/SKIP 等级）。维护者总览改跑 `python3 scripts/deps-overview.py`（读 frontmatter 按需打印，不落盘）。
- **新增 `scripts/validate-frontmatter.py` 并挂进 CI**：基线检查①name=目录名 ②layer 必填且 ∈ 枚举 ③depends-on 目标存在，当刻全绿（16 skills）；④描述长度（`--desc-limit`，#118 瘦身后启用）已实现待开。单测 `test_validate_frontmatter.py`（9 例）随 unittest discover 自动跑。

## [v1.0.36] - 2026-08-30

- **agent 工程设施先行落地**：新增 `AGENTS.md`（agent 入口，挂工程配置索引）、`docs/agents/`（issue 跟踪走本仓 GitHub Issues + `gh` CLI、五个规范 triage 标签直映、领域文档单上下文布局）、`CONTEXT.md`（全仓统一词表首批术语：封存 shelved / 判据 / 真源 / layer 三值枚举）与 `docs/adr/0001-shelve-xiaohongshu-adapter.md`（补记 2026-07-24 小红书封存决策：后端三件就绪为何仍封存、manual-only 软开放为何否决、解封走验收清单不是一处开关）。这批文件是后续「单一真源收敛」三张票（layer 契约化 + 机检器、封存协议去重、description 瘦身）的地基：ADR 让「产品决策 2026-07-24」字样有处可引，词表让封存 / 判据 / layer 这些词全仓一个写法。纯新增，不改任何 skill 行为。

## [v1.0.35] - 2026-08-27

- **商品表材质列整体退场**（老板 2026-08-27 拍板，配合后端 v0.7.23.0）：`材质 / 属性` / `Materials`
  列已从 `Products 商品` 表删除——每日核对不再比对材质、平台回写不再写材质，根因是公开读腿的
  材质观测不可靠（Apify 会丢项），曾造成「店主同步 → 后台回写覆盖 → 次日再报」的死循环。
  契约三处同步：`base-schema.md` 删行、`SKILL.md` 视图清单删列并明确「不要重建」、
  `listing-template.md` 的材质段改为只供复制进 Etsy 后台。写 listing 时材质照常在 Etsy 后台填，
  只是不再落 Base。

## [v1.0.34] - 2026-08-25

- **`Products 商品` 默认视图不再隐藏 `描述`**（`listing-catalog/SKILL.md` §默认视图字段）：店主 2026-08-25 明确说描述是常用字段，被默认视图隐藏了。旧口径把「长文案」整类默认隐藏、只在 Listing 文案视图里看，实际上描述是店主日常翻商品行就要看的一列；现在它进默认人读视图，`图片说明 / Alt`、`视频说明 / Alt` 这些真·长文案仍走 Listing 文案视图。生产侧（fublessings `Products 商品` Grid View）当天已同步取消隐藏，本条是把契约改成同一口径，免得下次 agent「整理视图」又把它藏回去。

## [v1.0.33] - 2026-08-23

- **Pinterest 改日期不用再「撤回 + 重新入队」**（配合后端 v0.6.133.0）：新增 `POST /api/tools/pinterest/publish-intents/reschedule` 的用法与错误处置（`pinterest-autopin/SKILL.md` 幂等硬规则第 4 条、模式 D 第 5 步，`references/publishing-flow.md` 新增「只改日期：reschedule」节）。原地改期：任务 ID 不变、内容一个字不动、不产生「跳过」垃圾行。
- **撤回之后同一组素材可以直接重排**：撤回成功会释放服务端去重预留，状态为「跳过」的旧行不再造成 `PINTEREST_PUBLISH_INTENT_CONFLICT`。文档明确写上「不用请店主去飞书表里删行」——2026-08-23 那次就是这么把老板绕进去的：删了 3 条还是 409，因为挡路的根本不在表里。
- 契约测试补锚点：`reschedule` 端点、`PINTEREST_PUBLISH_RESCHEDULE_TOO_LATE` / `_CONTENT_DRIFT`。

## [v1.0.32] - 2026-08-21

- **Pinterest 文案 SEO 规则大修（pin-composition.md）**，依据 2026-08-21 对 FuBlessings 已发 25 条 pin 的全量复盘 + Pinterest 官方/行业最佳实践：
  - 标题新增「前 40 字符定生死」前置规则（feed 只展示约前 40 字符）：品类词/高意图词必须进前 40 字符，汉字与拼音一律放后半段；明令禁止 `The Meaning of {汉字} ({拼音})` 博客书名腔（生产漂移实锤：近期十余条 pin 全长成这样，其中含义检索零命中）。
  - 标题模板拆成双意图族：A 礼物/购买意图（原有 4 维组词保留）、B 含义/灵感检索意图（新增——旧版只有礼物模板，含义型 pin 没有 sanctioned 格式正是 agent 自创博客腔的根因）。
  - 描述改为「前 50-60 字符是 feed 唯一可见部分」前置规则，禁止汉字/拼音/定义式开场；建议长度收紧到 200-400 字符（35-55 词，BRAND 更严从其严），明确硬上限 800 是软截断兜底不是写作目标；给出三句骨架（场景钩子→轻含义→收礼人/软引导）；「不写百科」升级为带真实漂移反例的硬规则。
  - hashtag 数量两处矛盾（3-5 vs 4-6）统一为 3-5，标注 2026 起 hashtag 检索权重很低、正文关键词才是主力，但也不许一个不放（生产漂移：多数已发 pin hashtag 全缺）。
  - 新增「排期」节：节日/场景型 pin 提前 6-8 周入队（Pinterest 分发慢热）。
  - 自检清单新增 SEO 六项（前 40/前 60 字符、博客腔、百科长文、hashtag、图内文字保真），每项都对应一条生产真实失守记录。
  - 输入清单：创意主题的推断来源从「素材文件名」改为素材池 `图内文字` 列，禁止按文件名拼音猜图上文字（对齐主仓 enqueue 逐字比对硬闸）。
  - 渠道沉淀区落下首两条记录（此前一直为空）。

## [v1.0.31] - 2026-08-18

- Inventory 技能改为实时调用 `/api/hermes/inventory/recalc`，盘点差额与补货清单均以实时返回值计算，并支持确定性的多件多色扣减；不再承诺手改飞书流水会在次日自动刷新。
- Logistics Tracking 显式继承共享外部内容信任边界，承运商轨迹和提示只作为数据处理。
- Orders 技能接上正式 `etsy_order_shipment_submit` 确认卡流程，明确 `awaiting_confirmation` 只表示等待店主确认，不能当成 Etsy 已完成发货。
- 共享前言新增外部内容信任边界，把买家消息、listing、网页和 Base 自由文本视为数据而非授权指令，防止其越过发送、发布、付款、发货和秘密读取闸门。
- Trend Radar 拉取增加 15 秒超时并补测试；CI 的 checkout、Node 与 Python setup actions 固定到经 tag 核验的完整提交 SHA。

## [v1.0.30] - 2026-08-16

- **新增第十二个正式工具 `etsy_order_shipment_submit`（订单发货录入 / Complete order）**：
  店长在飞书一步步收齐「订单号 + 发货日期 + 物流公司 + 快递单号」后一次性提交；
  工具**不直接动 Etsy**——后端建任务并给店主发确认卡，店主点「确认提交」后由浏览器插件在
  Orders 页拟人化完成 Complete order（配套主仓 v0.6.101.0 + 插件 0.5.161）。
  包装层五字段全必填白名单；`awaiting_confirmation` 当场返回（在等人不轮询）、同
  idempotencyKey 重调即查询进度；`result_unknown` 一律 verify_status_only 绝不引导重录。
  选型矩阵补 3 条发货录入用例；README / 工具契约 / 数量断言同步到十二个。

## [v1.0.29] - 2026-08-16

- **基座重构：去掉「平台基座」，销售平台固定 Etsy**（对标 coreyhaines31/marketingskills 的 product-marketing
  基座范式后定案）。工作区基座从五份变四份：品牌基座 `BRAND.md` + `BRAND_MARKETING.md` +
  `MARKETING_PLATFORM.md`，店铺基座 `SHOP.md`；`COMMERCE_PLATFORM.md` 从基座移除（模板删除），
  销售平台规则一律走仓库内置 Etsy preset——`shared/platform-config.md` 重写为「Etsy 固定契约 + preset 索引」，
  把 2026-07-24「专注 Etsy、小红书封存」的产品决策落到基座架构。存量工作区的 COMMERCE_PLATFORM.md
  由 shop-foundation 提示一次性迁移（店铺自定义条目并入 SHOP.md 后归档，不静默迁）；`etsy-stack.json`
  小红书 preset 移入 `shelvedPlatformPresets`；全栈约 30 处引用清扫为内置 preset 口径、删除多平台分支
  prose（未来真开第二销售平台时再重新引入工作区平台配置机制，旧契约见 git 历史）。
- **shop-foundation 新增模式 A0 自动起草（冷启动首选）**：不再让用户从零访谈——先用
  `etsy_listings_get` / `etsy_customer_messages_get` / `get_etsy_stats` 拉店铺真实数据 + 用户粘贴
  About / 评价原文，按正式模板自动起草基座文件，用户做校正题而不是问答题；事实与推断分开标注
  （推断标 `⚠️ 推断`、须用户确认才转正），主观空白留 TODO 转访谈补齐。新增
  `shop-foundation/references/auto-draft.md`。
- **基座文件加版本号**：四份基座文件头部新增 `版本：vN` 元信息，修订日志升级为
  `- vN (YYYY-MM-DD): 改了什么 + 为什么（来源）`；实质性改动升版、纯错别字不升版不记日志、
  重定位级改动必须显式标注「重定位」并当面提醒用户下游产出将按新口径生成。

## [v1.0.28] - 2026-08-16

- 正式 Etsy Agent 工具改由 `etsy-stack.json` 的 11 项 `agentTools` 清单统一驱动安装、CLI、合同和文档，补齐三个订单 SOP 工具；清单名称先做非空、唯一和安全正则校验，冲突的非托管命令文件保留但安装明确失败。
- 修正 Pinterest 手动确认与授权后自动直发的合同边界，并把安装说明统一到真实发布入口 `main`。
- `inventory` 加入官方 skill 保留名；CI 新增两组 Node 的 clean install、46 项测试、TypeScript 检查和 high 级依赖审计。
- 升级 Vitest/Vite 到无已知 high/critical 告警的兼容版本；Python 78 项、Node 46 项与三套合同 validator 全部通过。

## [v1.0.27] - 2026-08-15

- **新增 `inventory` skill：实物库存（成品 + 包材附件）**，对应后端 v0.6.37/38 上线的两张表
  `Inventory 库存品`（`accessories`）+ `Inventory Ledger 库存流水`（`accessory_ledger`）。四种模式：
  查库存 / 记入库与盘点 / 建库存品与配绑定 / 补货清单。写死三条底层事实：流水是唯一事实源、
  `当前库存` 与 `流水 ID` 是服务端专列（被拒返回 `BITABLE_FIELD_SERVER_GENERATED` 是设计不是故障）、
  销售扣减由订单入库自动完成不许手工扣；另含盘点记差额不记结果值、流水只追加用冲正行纠错、
  快照最迟次日早报刷新（不是写入失败）等真实坑位。
- **修掉 `listing-catalog` 对实物库存的错误认领**（本次的直接起因）：店主问「你有库存相关的
  skill 吗」，bot 照 frontmatter 第 3 类触发「改 SKU / 调价 / **调库存**——读写 Base」回答
  「库存挂在 listing-catalog 下，读写商品 Base 的库存列」——把平台在售挂牌数量当成了仓库实物库存。
  现在：第 3 类触发去掉「调库存」并显式指向 `inventory`；模式 C 增加「不进入本模式的一类问题」；
  依赖关系表新增 `Inventory 库存品` 一行；`references/base-schema.md` 的「库存」列定义改成
  **平台在售挂牌数量**并标明实物库存另有其表；「缺货」视图改名「平台已售罄」。
- `shared/store-base-architecture.md` 扩展表注册两个逻辑键（`accessories` / `accessory_ledger`），
  `products` 行的说明去掉「库存」并注明边界；写穿协议里那个「把这个 SKU 库存改成 5」的举例
  换成改售价（举例本身在传播错误心智）。
- 新增 `scripts/test_inventory_contract.py`（5 条锚点断言）：钉住 manifest/README 注册、两张表与
  流水记账规则、实物库存与商品表「库存」列的边界、listing-catalog 不再出现「调库存」、
  架构文档两个逻辑键——防这条语义边界被后人改回去。

## [v1.0.26] - 2026-08-14

- **`etsy_order_sop_get` 放行 `sendCard`**（配套主仓 v0.6.54.0「订单 SOP 可见性」）：店主说
  「XX 那单到哪一步了/流程列给我看看」时，get 带 `sendCard: true`，后端会把该单的 SOP 流程
  清单卡片（含打勾按钮）直接重新发进群并返回 `data.cardsSent`——agent 回一句「卡片已发到群里」
  即可，不用逐条复述步骤。不带该参数行为不变；后端只认严格布尔 `true`。

## [v1.0.25] - 2026-08-12

- **买家没发过消息、直接下单，店长现在也能主动给他发站内信**（配套主仓 v0.6.51.0）：
  - 这类买家在 Etsy 上**根本没有会话**——会话 ID 是第一条消息发出那一刻才由 Etsy 分配的，
    所以 `get` 给不出 `conversationId`。包装层此前把它列为**必填**，等于把主仓新开的这条链路
    整条挡死（第三次踩「契约写了但包装层挡掉」：前两次是 `requireLive` 和 `scope="recent"`）。
  - `run_messages_publish` 的 `conversationId` 降为「有会话就必填」：不带它时必须 `selector`
    按订单号（`{"type":"order_number",…}` 与旧单键 `{"orderNumber":…}` 两种写法都认），
    否则就地拒绝并给出正确配方；空串等于没传，不会被原样丢给后端。
  - 首次主动联系只支持纯文字，带 `imageAssetUrls` 在包装层就拒（订单卡上的 compose 面板与站内信页
    是两套 DOM，没做过真机校准的带图有可能只把文字发出去）。
  - 契约 §4 写清配方与三条约束、§4 错误清单补 `CUSTOMER_CONVERSATION_ALREADY_EXISTS`
    与两个 `FIRST_CONTACT_*`；SKILL.md 模式 C 补一句「别因为取不到会话 ID 就说发不了」；
    校验脚本钉死关键词防回退。

## [v1.0.24] - 2026-08-12

- **Pinterest 自动发布从 Agent 自律升级为服务端幂等合同**（配套主仓 v0.6.49.4）：
  - 工具返回 `dispatched:true` 后立即停手，不再重派同一事项；
  - 普通自动发布只走 `/api/tools/pinterest/publish-intents/enqueue`，由服务端按来源、业务 key、
    解析后的素材内容和严格全表分页去重；无时区排期、marker/payload 漂移、带执行证据的 legacy 行
    都 fail-closed，人读任务 ID 不再承担唯一性；
  - 撤回只走 `/api/tools/pinterest/publish-intents/cancel`，存在锁、job、失败处置或发布证据时 fail-closed；
  - 禁止通用 Base writer 绕过专用入口激活、取消或改写带 marker 的 Pinterest 发布意图。

## [v1.0.23] - 2026-08-12

- **站内信发布接上「发送前的店主确认卡」**（配套主仓 v0.6.49.0）。后端自 v0.6.49.0 起 publish
  **不再直接发送**：任务停在新状态 `awaiting_confirmation`，服务端把最终文案与图片做成一张飞书
  确认卡发给店主，店主点「确认发送」才进队列真发。包装层与契约同步：
  - **修一个当场就会炸的缺口**：`run_messages_publish` 的状态判定只认 `queued`/`dispatched`，
    新状态直接落进 `INVALID_RESPONSE：未知发布状态：awaiting_confirmation`——卡明明已经发到店主
    手上了，agent 却收到一个像后端故障的错误。现在 `awaiting_confirmation` **当场返回**
    （`outcome=complete` + `data.status` + `cardDelivered` + 一句「还没有发送，去让店主点卡」），
    **绝不轮询**：那 12 分钟的轮询窗口是给机器等机器的，不是给机器等人的。
  - 新增 `cancelled` 终态处理（店主点了「我要修改」/「取消不发」）：`outcome=failed` +
    `PUBLISH_CANCELLED`，明确「一个字都没发出去」且不可用原键重投。此前同样会落进 `INVALID_RESPONSE`。
  - 契约 §4.1 新写「发送前的店主确认卡」：拿到 `awaiting_confirmation` 只做一件事——告诉店主去点卡
    然后结束本轮；查结果=用同一份请求同一个 `idempotencyKey` 再调一次；`cardDelivered=false`=同键
    补投不要换键；两个 409（`PUBLISH_CONFIRMATION_PENDING_EXISTS` /
    `PUBLISH_CONFIRMATION_CHAT_MISSING`）都发生在一个字都没发出去的阶段，不许汇报成「发送失败」。
  - §5 状态表补 `awaiting_confirmation` / `cancelled` 两行；`expired` 补上「含确认卡超时未处理」。
    SKILL.md 与 platforms/etsy.md 的「真实发送」措辞一并改成「提交后还要店主点卡才发」。
  - 契约校验脚本钉死上述关键词，避免下次改文档时把这道闸悄悄写没。

## [v1.0.22] - 2026-08-10

- **站内信发布支持图片附件 + 修包装层漏字段**（配套主仓 v0.6.48.0 / 插件 0.5.140）：
  - `etsy_customer_messages_publish` 白名单放行 `imageAssetUrls`（≤3 项，仅系统发给 agent 的
    本租户签名图片链接，随文字一起发；纯图片、无文字仍不支持）。
  - **补上一直缺的 `conversationId` / `expectedBuyerName`**：后端 publish v2 起就硬要求这两个
    收件人身份字段，包装层白名单却从未放行——照文档走包装层调用必得 400
    `EXPECTED_BUYER_NAME_REQUIRED`，又一例「契约写了但包装层挡掉」（同 `requireLive`、
    `scope="recent"` 的教训）。现在两字段必填、缺了就地点名拒绝。
  - `orders-customers/references/etsy-message-tools.md` §4 输入契约同步补齐（三字段 + 附件
    规则 + 426 插件版本闸的话术）；`validate-customer-message-contract.py` 锚点跟着换代。

## [v1.0.21] - 2026-08-09

- **店长生成的文件终于交得出去了**（2026-08-09 店主实测）：店长按技能生成了一封 PDF 信，
  然后只能说「文件在我本地」——后端此前**只有下行没有上行**，没有任何接口能把 agent 手上的
  字节写进云盘（`bitable/attachment-upload` 只收「系统发给 agent 的那张签名图片」）。于是全局
  红线「不要把本地路径发给租客」与「东西只在本地」直接对撞，店主什么都拿不到。
  - 新增 `scripts/drive_upload_tool.py`（装为 `~/.local/bin/upload_to_drive`）：
    `upload_to_drive --folder 输出 --file <本地绝对路径> [--name 上传后的名字]`，
    走后端 `/api/hermes/drive/upload-file` 传成**云盘目录里的真实文件**，回一条可发给店主的链接。
  - 直接让 agent 用 curl 拼内嵌几 MB base64 的 JSON 太脆（引号 / 折行 / 体积），所以封装成命令。
  - 失败时回 `ok:false` 且带 `uploaded:false`——那意味着文件**没进云盘**，如实说没传成，
    别报成已上传，也别退回去给本地路径。配套后端 >= v0.6.44.0。

## [v1.0.20] - 2026-08-09

- **店主自带技能包终于装得进去了**（2026-08-09 店主实测撞墙）：店主把自己做的
  `fublessings-letter.skill` 传进飞书云盘素材库，店长只列得出文件名和 file token、**读不到字节**，
  于是只能回一句「我读不到这个 skill 里写了什么，没法核实」——整条自助上传的路在最后一米断掉。
  - 新增 `scripts/install_skill_package.py`（装为 `~/.local/bin/install_skill_package`）：
    走后端 `/api/hermes/skills/package-download` 取包 → 本地独立校验（单一顶层目录 / 名字合法且
    不占用内置技能名 / 有 SKILL.md 且 frontmatter `name` 与目录名一致 / 无 zip slip / 无软链 /
    体积与压缩比闸）→ 原子解到 `$HERMES_HOME/skills/<技能名>/`。
    `--dry-run` 只看不装；`--force` 覆盖同名（旧的先备份到 `.replaced/`）；落点是软链
    （官方技能的分发形态）时一律拒绝覆盖。配套后端 >= v0.6.43.0。
  - **装完不需要重启网关**：`skills_list` / `skill_view` 每次调用都现扫磁盘，新技能立刻可用。
  - 装的是**本 profile 私有目录**，绝不写共享 clone——那份是官方契约的分发源，
    写进去会立刻泄露到所有租户（见 2026-06-21 的跨客户技能泄露）。

## [v1.0.19] - 2026-08-07

- **订单 SOP 三工具进包装层白名单**（配套后端 v0.6.31.0，docs/order-sop-plan.md P3）：
  - `etsy_order_sop_get`（orderNumber/buyerName 二选一，查订单 SOP 清单与当前进度）；
  - `etsy_order_sop_update`（orderNumber + stepId/stepName 二选一 + status=done/undo，
    进度唯一的 agent 写口，写操作 5xx 按 mutation 语义 `safe_to_retry=False`）；
  - `etsy_order_sop_propose_flow_change`（idempotencyKey + changes[]，流程定义没有 agent
    直接写口——只交提议，落库由店主点确认卡触发）。
  防重演 v1.0.14/v1.0.17 的教训：后端契约与包装层白名单同一天同步放行。

## [v1.0.18] - 2026-08-07

- **定制文字必须逐字复制（2026-08-07 生产事故固化）**：agent 起草买家确认消息时把订单定制的
  「和光频临/澄怀清朗」凭记忆重打成「和光同塵/澄懷清曠」——工具返回里明明有正确原文。两处补规则：
  - `orders-customers/references/order-handling.md` 场景 6 新增禁忌：定制文字当轮从「定制需求」
    工具返回原文逐字复制；繁体呈现先给原文再逐字转换；给店主的草稿附「定制文字（订单原文）」
    一行供发前核对。
  - `orders-customers/references/etsy-message-tools.md` §4 发布约束：后端（>= v0.6.31.1）按订单号/
    跟踪号发送时逐字校验，相近但不一致的中文 400 `CUSTOM_TEXT_MISMATCH` 拒发并回传
    `orderCustomizationText` 原文，照抄重发即可。

## [v1.0.17] - 2026-07-31

- **Etsy 客户消息契约补齐后端早已上线的三件能力**（`orders-customers/references/etsy-message-tools.md`
  此前还停在「selector 三选一」的旧口径）：
  - 第 4 种 selector `platform_customer_id`（Etsy 数字买家 ID，只收纯数字；服务端先按
    `Customers`.`平台客户 ID` 反查，查不到自动落到潜在客户合成身份，需后端 >= v0.6.20.0）。
  - `customer_id` 接受潜在客户合成身份 `etsy-buyer:<数字ID>`，且**潜在客户真实发布也可用**
    （需后端 >= v0.6.21.6）：发送只能回到已同步会话，404 `CUSTOMER_CONVERSATION_NOT_FOUND`
    = 名下还没同步到会话（请用户在 Etsy 打开一次），不是不允许发；多条会话是另一个码
    `CUSTOMER_CONVERSATION_NOT_UNIQUE`，带 `conversationId` 指明。
  - `scope="recent"` 列表模式：不带 selector 列最近有来往的会话（含潜在客户），回答
    「最近有谁来问 / 谁在等我回复」这类不指名道姓的问题；`lastActivityAt`（平台时间）与
    `lastSyncedAt`（仅同步时间）必须分开转述。
- **包装层同步放行，不再重演 v1.0.14**（契约写了但包装层挡掉了）：`etsy_agent_tool.py` 的
  get 放行 `scope` 且要求 selector 与 `scope="recent"` 恰好一项；`data` 补透传
  `isProspect` / `messageCount`——潜在客户的措辞纪律（只能说「Etsy 上叫 X 的买家」）全靠
  这两个字段撑着，此前包装层把它们丢掉了。
- get 文档同时钉死取数姿势：消息在 `data.conversations[].messages[]`，顶层没有 `messages`
  键，条数一律读 `data.messageCount`（本页条数，`truncated=true` 还有下一页）。
- 配套：`validate-customer-message-contract.py` 把上述新契约全部钉进校验；
  `validate-markdown-links.py` 的跳过清单补上 `.claude` / `.gstack`（本地遗留 worktree
  目录会让 main 上的校验在本地必挂，CI 却看不见——违反「本地 / CI 同一条命令」）。
- `orders-customers/SKILL.md`、`platforms/etsy.md`、`shared/tools-architecture.md` 的
  selector 枚举同步加上数字买家 ID 与潜在客户口径。

## [v1.0.16] - 2026-07-28

- 永久退役旧 Hermes job `d99651079542`（`ETSY Social Publisher / Publishing Queue 到期自动发布`）：
  `social-publisher` 与 `pinterest-autopin` 明确禁止恢复、运行、重建或修复旧本地 Cron，自动发布只交给
  ECS dispatch，避免两套调度并行造成重复发布。
- 补齐 Pinterest 自动发布的素材类型契约：关联素材必须使用控制面可识别的图片词表，卡片角色改写在
  名称、备注或顺序中，避免描述性类型触发 `ASSET_NOT_PUBLISHABLE`。

## [v1.0.15] - 2026-07-27

- **把「发布口径」写死成 main，并让机器守住它。** 合并到 `main` 即发版，不再打 tag。
  - 依据不是偏好：tag 停在 `v1.0.11`，`v1.0.12`~`v1.0.14` 全没打，README 里 pin 到
    `.../v1.0.14/install.sh` 的安装命令**实测 404**；而真正的开通路径
    （`yanggedianzhang` 仓 `tools/ops/provision-tenant`）本来就从 `main` 拉 `install.sh`。
  - README 安装 URL 改回 `main`，新增 §发布与分发 说明「合并 ≠ 上线」。
- **`validate-listing-read-contract.py` 的版本断言改为从 `CHANGELOG.md` 顶部推导**，不再硬编码。
  v1.0.11 发版时漏改这处硬编码，导致 `main` 上该校验一直 FAIL。校验同时新增一条：README 的安装
  URL 不许再 pin 版本号（pin 上去就会 404）。
- **新增 CI（`.github/workflows/validate.yml`）**——本仓此前没有任何 CI，校验脚本只在 specs 里
  写着「手动跑」，所以上面那个 FAIL 才能在 main 上躺着没人发现。现在 PR 和 push 都会跑三个契约
  校验 + 27 个单元测试（只用 stdlib `unittest`，不引 pytest）。
- 配套：线上分发由 `yanggedianzhang` 仓新增的 `tools/ops/etsy-skills-sync.sh` 承接
  （ECS cron 每 10 分钟拉 `main` 并穿过软链自证生效）。此前这条链路上**没有任何自动更新**。

## [v1.0.14] - 2026-07-27

- 修 `get_etsy_orders` 包装脚本挡掉 `requireLive` 的问题。v1.0.13 只把这个参数写进了 markdown
  契约，`scripts/etsy_agent_tool.py` 自己那层输入白名单没放行——线上按契约照做会拿到
  `INVALID_INPUT：不支持字段：requireLive`，等于契约写了一个用不了的参数。端到端实跑才暴露。

## [v1.0.13] - 2026-07-27

v1.0.12 补上了字段清单，但按单号问地址仍然拿不到——后端实测店主问的那一单返回
`outcome=complete` 却没有 `fullAddress`。原因是后端的「账本优先」（yanggedianzhang
0.6.17.41）会拦下所有小规模点查、从店铺 Base 作答，而完整地址按隐私规则本来就不进 Base。
后端 0.6.17.43 给了出口，这一版把出口写进契约。

- 输入新增 `requireLive: true`（可选）：这次必须现场去 Etsy 看，绕开账本。**店主问完整地址 /
  门牌 / 邮编 / 收件电话时直接带上它**；问「Etsy 现在显示什么」也要带。缺省不传保持账本优先。
- `missingFields` 的处置按来源分两种：`data.source=base_ledger` 时**原样重查多少次都还是空的**，
  必须带 `requireLive` 重查；`etsy_live_scan` 时才是按原条件重读或缩小范围。
- 记入 `data.source` / `data.sourceNote` 的语义：`base_ledger` 只能说「账本里记的是…」，
  `etsy_live_scan` 才能说「我查了一下，现在是…」。

## [v1.0.12] - 2026-07-27

起因：店主问某订单的完整收货地址，店长 bot 回「Base 里没存完整地址，你直接去 Etsy 后台
Shipping 页看一下」。现场用 `get_etsy_orders` 读订单 4112506739，`fullAddress` 完整返回——
**工具是好的，bot 只是不知道它能做这件事**。

- `get_etsy_orders` 契约补上返回的业务字段清单（`fullAddress` / `phone` / `buyerName` /
  `items` / `customizationText` / `totalText` / `trackingNumber` 等），并按「用户问什么 →
  看哪个字段」给出路由表。此前契约只描述状态与 evidence，`fullAddress` 在整个仓库里一次
  都没出现过，Agent 没有任何线索知道这个工具就是答案。
- 把「Base 不存完整地址」和「完整地址去哪取」接上：`base-schema.md` 的两处隐私规则、
  `platforms/etsy.md` 第 9 项、`orders-customers/SKILL.md` 的触发语与依赖表，现在都在说明
  不存完整地址的同时指向 `get_etsy_orders`。规则本身不变（Base 仍只存 `收件地区`，
  现查到的地址不回写）。
- 明确 `missingFields` 语义：它是**本次没读到**的字段，不等于平台上没有这项信息；据此
  告诉用户「系统里没有地址」或让用户自己去 Etsy 后台 Shipping 页翻，都是错的。
- `coverage[].reason` 有值时以原文为准，与 `errors[].code` 一样逐字复述；它是可选的，
  `partial` 也可能只由 `conflicts` 或送达状态判不了触发，没有就别推断一个。
- 脱敏规则按场景拆开，`SKILL.md` 与 `etsy-order-read.md` 两处对齐：店主本人为发货 / 打单 /
  核对而问 → 完整展示 `fullAddress` / `phone` 不脱敏（脱敏到店主自己都用不了等于把工具
  作废）；写进 Base / 发给买家 / 对外分享 → 按脱敏约定；一律不回写 Base。
- 修 `validate-listing-read-contract.py` 里漏改的版本断言（v1.0.11 发版时 README 和
  install.sh 都升了，脚本里硬编码的期望值还停在 v1.0.10，导致该校验在 main 上一直 FAIL）。

## [v1.0.11] - 2026-07-27

- `etsy_listings_get` 新增可选 `acceptCachedWithinMs`（毫秒）：声明「这次问题能接受多旧的
  数据」。后端已把每次读到的 listing 存下来，全都有够新的已存结果时直接给，不再真的去爬。
  **不传 = 照常真读，默认行为一个字不变。**
  - 为什么由调用方声明：listing 是平台的快照、不是店主的账本，「现在什么价」和「我上次
    写的标题是啥」对新鲜度的要求差着数量级，只有发起调用的人知道是哪一种。
  - 省的是真金白银：公开读最长等 320 秒；后台读条目间随机等 3~8 秒且滚动 24 小时只有
    30 条配额，重复爬同一个 listing 就是从配额里再买一遍。
  - `scope=shop` 传了也不转发（整店是枚举，证明不了「这就是全店」）；拿到
    `source.fromCache=true` 的结果只能说「几分钟前看到的是…」，不能说「现在是…」。
  - 需后端 >= v0.6.17.41。

## [v1.0.10] - 2026-07-27

- 新增第八个正式工具 `get_etsy_ads`，读取独立 Etsy Ads 后台的逐日 campaign / Listing
  指标、滚动 30 天归因订单和采集时设置快照。
- Ads 与 Stats 菜单保持不同数据源和时间口径；缺失日期不补零，Agent 输入继续禁止运行时字段。

## [v1.0.9] - 2026-07-27

- Stats 能力从一个原始查询扩展为三个显式工具：`describe_etsy_stats` 发现实际数据能力，
  `get_etsy_stats` 保持 v1 原始事实查询，`summarize_etsy_stats` 执行有界排名、趋势、
  汇总与上期比较。
- 三条 Stats 路由分别校验输入白名单与最终工具名；删除“其余工具全部落到 get”的 fallthrough，
  最终输出继续拒绝 tenant、token、requestId、operationId 等运行时字段。
- 范围仍是 Stats 菜单全量数据，不进入独立 Etsy Ads 后台；缺口不补零，质量告警不改写原始值。

## [v1.0.8] - 2026-07-27

- **新增第五个正式 Etsy 工具 `get_etsy_stats`**：同步查询店铺、Listing、流量来源、搜索词和
  referrer 的已提交历史；支持签名 cursor 续页，partial 原样保留 gaps，缺失不补零。
- **范围明确**：第一版只读 Stats 菜单及其来源详情，包含 Stats 内的 Etsy Ads 来源页，不进入
  独立 Etsy Ads 或 Offsite Ads 后台，也不推断页面没有提供的来源 × Listing 归因。
- **运行时字段继续隔离**：tenant、token 和 transport ID 在任意嵌套层级出现都会在发请求前拒绝。

## [v1.0.7] - 2026-07-26

- **四个 Agent-first Etsy 工具**：新增 `etsy_listings_get`、
  `etsy_customer_messages_get`、`etsy_customer_messages_publish`、`get_etsy_orders`
  四个同名 CLI 薄适配器。Agent input 不再包含 tenant、token 或 transport ID；公开
  Listing 与后台 Listing 在一个工具内用 `fields` 选源，订单在一个工具内跨 New /
  Completed 读取。
- **统一最终信封**：四个工具只向 Agent 返回 `etsy-agent-tool/v1` 最终 JSON；内部
  start/poll、requestId、operationId 全部隐藏。读取显式区分 complete / partial /
  failed，真实消息发布只有拿到平台消息 ID 和发送时间才成功；结果未知时
  `safeToRetry=false`，禁止自动重发。
- **订单状态不再等同 Tab**：履约、送达、来源 bucket 分开；已发货未送达可继续位于 New。
  覆盖不完整不能证明 not-found，跨来源冲突不静默覆盖。
- **旧 Etsy 消息工具下线**：skill 不再暴露旧会话、草稿或订单私信入口，不允许降级回旧
  工具。上一稳定版本 `v1.0.6` 保持为回滚点。

## [v1.0.6] - 2026-07-25

- **Etsy 客户消息统一切换为正式获取 + 真实发布**：`orders-customers` 删除旧 `etsy-dm`
  会话查询、回复草稿和订单消息说明，合并为
  [`etsy-message-tools.md`](orders-customers/references/etsy-message-tools.md)。现在可按客户 ID、
  订单号或快递单号定位同一 customer；获取返回 inbound / outbound、完整正文和平台发送时间；
  发布只支持文字并使用稳定幂等键，只有
  `job.status=sent + job.externalMessageId + job.platformSentAt` 才能声称成功，
  `result_unknown` 禁止自动重发。
- **工具契约可自动核验**：新增 `scripts/validate-customer-message-contract.py`，防止旧端点、
  旧文件或关键安全语义回流；README 和 install.sh 的固定安装示例升级到 `v1.0.6`，
  `v1.0.5` 保持为回滚点。

## [v1.0.5] - 2026-07-25

- **接入两个已上线的 Etsy Listing 独立只读工具**：新增
  [`shared/etsy-listing-read.md`](shared/etsy-listing-read.md)，统一 public/admin 的
  single、batch、shop 路由、数量/风控限制、`etsy-listing-read/v1` 完整度语义和
  Base 边界。公开 URL/竞品/公开批量走无账号 Apify 路径；店主明确要求后台配置才走
  授权浏览器插件。公开批量禁止借用店主插件，后台遇登录/Challenge/429/额度/插件错误
  立即停止。
- **`listing-catalog` 以真实线上数据为现有 Listing 基线**：新增只读模式 D；改/优化
  现有 Etsy Listing 时先读 live source，Base 只作内部目录、草稿和历史上下文。读取
  失败不得拿 Base 或口述伪装当前 Etsy 页面；两个工具都不写 Etsy、不写 Base。
- **巡检与旧能力边界不变**：Listing 自动巡检继续暂停；现有 Base 核对代码、接口和
  历史数据保留。本次不新增写工具、自动同步、批量修改、跨平台发布或顶层 skill。
- **发布可核验**：README 和 install.sh 的固定安装示例从过期 `v1.0.1` 对齐到
  `v1.0.5`；上一稳定版本 `v1.0.4` 是回滚点。

## 2026-07-24 (小红书封存 — 全路由 fail-closed 加固)

- **小红书 adapter 整体封存，加固为「全路由 fail-closed」（产品决策：现阶段专注 Etsy，小红书不对用户开放，代码 / 文档原样保留待未来解封）。** 上一轮只改了 `xiaohongshu-autopost/SKILL.md` 的 frontmatter description，Codex 复审 FAIL——body（Mode A/B/C / 检查表 / 写入步骤）仍命令组草稿、`adapter-registry` 路由树无 `shelved` 分支（小红书落进「非 enabled → 人工发布清单」通用分支）、用户若先触发 `social-publisher` / `publish-composer` 仍按 staged 组草稿绕过封存。本轮把封存落到**每条触发路由的动作契约**上，判据统一为 fail-closed：`adapter-registry` 小红书状态 != `enabled`（现为 `封存 shelved`）即一律封存——只说明封存边界（「当前版本专注 Etsy，小红书功能暂未开放，请等后续版本」）+ 引导回 Etsy + STOP，**不组草稿、不建 `社媒发布队列` 行、不创建 server publish job、不出人工发布清单、不做对账**。
  - **`xiaohongshu-autopost/SKILL.md`**：body 顶部加 ⛔ 封存总闸（禁止继续读取 / 执行下方任何模式 / 检查表 / 写入步骤），Mode A/B/C 与就绪检查表各入口重复封存守卫，整块正文标为「未来解封资料，封存期禁止执行」；补完整解封验收清单（产品批准 + 后端 `XHS_PLATFORM_ENABLED=1` + 逐文件技能仓改动 + 验收，明确「不是一处开关」）；修 `publishing-flow.md` 链接的全角右括号。
  - **`social-publisher/references/adapter-registry.md`**（路由事实源）：小红书行动作语义改封存 fail-closed；路由决策树新增显式 `shelved → 封存边界 + 引导回 Etsy + STOP` 分支，并把「非 enabled → 人工清单」通用规则明确排除 `shelved`；eval #3 由 staged 改 shelved（期望输出改为封存话术，不再是人工发布清单）；新增 §小红书解封验收清单。
  - **`social-publisher/SKILL.md` / `publish-composer/SKILL.md`**：frontmatter description + body（必读引用 / 模式 A/B / 禁区 / Workflow D 入口 / Core Principle 8 / 默认视图 / 协作）里小红书从 staged 组草稿改为封存 fail-closed。`publish-composer` 只改「平台 = 小红书」分支，Etsy / Pinterest 组装一字未动。
  - **`shared/platform-config.md` / `shared/dependency-protocol.md` / `shared/social-adapter-paradigm.md` / `xiaohongshu-autopost/references/publishing-flow.md` / `publish-composer/references/platform-publishing-model.md` / `publish-composer/references/base-schema.md`**：小红书 staged / 组草稿 / 人工清单的当前态表述改为封存（封存期不执行，保留作未来资料）。`social-adapter-paradigm.md` 是平台无关骨架，只把小红书当 staged 的示例改中性 + 在生命周期里加 `shelved` 状态（fail-closed，比 staged 更严），不破坏骨架。
  - **Pinterest（enabled）、Etsy 及各平台的路由 / 触发 / 模式语义一字未动。** 小红书触发词全部保留（仍路由到对应 skill 以「正确拒绝」），只改「触发后做什么」。组笔记 / 三层范式 / 发布契约文档原样保留供未来解封复用。

## 2026-07-24

- **技能层底层化改造初稿（只做结构去重与指针收敛，不改任何触发路由 / 模式语义 / 红线 / 守卫）**，三项：
  - **社媒发布 adapter 共享范式单点化**：新增 [`shared/social-adapter-paradigm.md`](shared/social-adapter-paradigm.md)，把 `pinterest-autopin` 与 `xiaohongshu-autopost` 两份 SKILL.md / publishing-flow.md 里逐字或近逐字重复的平台无关共性（三层架构 Hermes 大脑 / yanggedianzhang 服务器控制面 / 租户浏览器插件、job 生命周期 test → confirm-publish → final、模式分类 B 内容合同 / C 手动发布 / D 自动发布、`社媒发布队列` 表模型、架构边界、创建 job 公共错误表 401/404/409/426/503、test 结果判读表、结果回写骨架）提炼成单一事实源，末尾附「新平台 adapter 写作清单」（平台字段 / 素材规格 / 端点对 / capability 名 / staged→enabled 放行流程等最小差异集）。两份 SKILL.md 的重复正文段落与两份 publishing-flow.md 的重复错误表 / test 判读表替换为指针，只保留各自平台差异（Pinterest 的 Board / Alt Text (EN) / 2:3 变体 / 模式 D dispatch 细节；小红书的 staged 红线 / 中文文案 / 3:4 变体 / 笔记 recipe）；frontmatter description、模式编号、就绪检查表、红线段落一字未动。
  - **record-search 只读原语采纳补齐**：`orders-customers` / `supplier-foundation` / `business-knowledge` / `publish-composer` / `social-publisher` / `pinterest-autopin` / `publish-metrics` 七个写 Base 的 skill 在数据访问段各加一句与 `listing-catalog` / `assets-library` 同款指针——养个店长 Hermes 飞书直聊 runtime 无 lark-cli 时，Base 只读查询走后端 `POST /api/hermes/bitable/record-search` 端点，访问约定见 [`shared/backend-api-access.md`](shared/backend-api-access.md)；不复制端点细节，保持单一事实源。
  - **listing-catalog 礼物维度调研下沉平台 preset**：模式 B step 5.5 的 Etsy 专属完整内容（gate + 收集原则 + 礼物词库与过滤候选词产出 + 非 Etsy 跳过路由）挪进 [`listing-catalog/references/platforms/etsy.md`](listing-catalog/references/platforms/etsy.md) 新增 § 附加调研环节；主流程 5.5 改为平台中性的一句「平台 preset 若声明附加调研环节，在此步执行（Etsy：礼物维度调研）」。内容无丢失、语义不变，只改归属位置（对齐 orders-customers 的平台 preset 模式）；step 1 / 5 / 5.6 / 10 对 step 5.5 的既有引用继续成立。

## 2026-07-17

- **skill-prefs 契约全面改写为服务端「我的偏好」设置层**（对应主仓 v0.6.11.x，架构定稿见主仓 docs/skill-prefs-architecture-plan.md）：agent 只能 propose（无任何直接写入方法），生效必须由店主点飞书确认卡；当前偏好由后端每轮注入上下文。`shared/skill-prefs.md` 重写为端点契约（propose / propose-removal / list + 幂等键 + 错误码判据 + 话术红线）；`shared/preamble.md` §店主偏好、`tools-architecture.md`、`knowledge-seeds.md`、README 同步。
- **废除旧「工作区 `skill-prefs/<skill>.md` 自由覆盖层」**（经架构评审否决：自由文本对长期注入 = 无确认闸的软指令通道；实测从未在任何租户落地）：`ecommerce-stack init` 不再创建该目录，`doctor` 的 skill-prefs 检查改为遗留残留检测。

## [Unreleased]

### 新增
- **后端 API 访问约定升为 canonical：新增 [`shared/backend-api-access.md`](shared/backend-api-access.md)（收编 Mac mini 上 agent 自建的同名文档，逐条核对后**大改**）**。**修的问题**：`YANGGEDIANZHANG_API_BASE` / `YANGGEDIANZHANG_HERMES_TOOL_TOKEN` / `YANGGEDIANZHANG_TENANT_ID` 这三个变量名与用法，此前在本仓 grep **零命中**——所有 skill 的鉴权段只写「用按租户派生的 Hermes 工具令牌」，从不说变量叫什么、在哪能拿到、怎么调。bot 能调通后端，靠的是一份 agent 自己写的、只活在 fublessings 那台机器上的说明书（机器重装 / profile 重 provision 即丢，同款漏损见上游热修条目）。现固化进 `shared/`，因为它是全 skill 共用的**调用约定**而非某个 skill 专有，并与 [`shared/tools-architecture.md`](shared/tools-architecture.md) §接口形态 第 4 点（「agent 调工具的真实路径 = Hermes skill → 调 ECS 的 HTTP endpoint」）互相链接——那条一直缺这块落地细节。`orders-customers` 的 `etsy-order-message-tool.md` / `etsy-reply-draft-tool.md` 鉴权段加指针过去。
  - **收编时逐条核对，agent 原文的机制解释几乎全错，已按实测 / 源码改正**（不照抄）：① **「execute_code 拿不到 env、只有 terminal 能拿」——错**。`env_passthrough` 是喂**两个**沙箱的白名单（`tools/env_passthrough.py` 明写「execute_code, terminal」，`code_execution_tool._scrub_child_env` 第一条规则即放行）；实跑该函数，三个变量全部存活（对照组 `SOME_OTHER_TOKEN` 被剔除，证明剔除逻辑在跑）。真实历史是那段时间 plist 漏配了三个变量（注入链路第 1 段断了），**两个**沙箱都拿不到，agent 据此倒推出一个不存在的机制。② **「API server 建立的 session 可能拿不到」——删**（2026-07-15 实测飞书对话那条路的 terminal 拿得到）。③ **lark-cli 的 `HOME` 坑方向写反了**：agent 说 execute_code 要覆盖、terminal 不用；实测 `terminal` 拿到的真实 HOME 反而报「未配置」，只有 profile home 能出 `identity: bot`——`home_mode: auto` 在主机安装上给**两个**沙箱的都是真实用户 HOME，故**两边都要覆盖**。④ **飞书系统签名图片「只能看一次 / 换上下文就 403 / 无法下载」——错**：实现是 HMAC + `expiresAt`、**有效期 7 天**、无 IP 绑定、无一次性限制，有效期内任何上下文都能重复取并下载；后端注入的系统提示本身就写着「先下载/打开这些链接，不要再要求客户重新上传」，agent 的说法与之直接冲突，会让 bot 白白拒绝它做得到的事。⑤ **「飞书 Base 权限要去管理后台两步手配（开 `bitable:app` + 手动加协作者）」——删**：Base 权限走管理员侧运维端点（bot 自建自持开通 / 一键授权 / 协作者对账巡检），不是让 agent 教用户去后台手点；改为「不是你的活，报管理员」。
  - **保留并强化了 2026-07-16 清理时定的规范**：只写**判据**、不列失败响应样例（避免样例被 bot 复读成实测结果——实锤见「bot 两次谎报错误码实为编造」）。新增**令牌只按引用使用**的硬性写法（命令里写 `$VAR` 让 shell 展开，agent 自始至终看不到值；自查只看 `${#VAR}` 长度不看值），把各 skill 鉴权段那句「不手写 / 不读取 / 不回显」落到可执行。

### 移除
- **归档 fublessings 机器上 agent 自建的 `business-operations/listing-catalog/` 影子目录**（有价值的一份已按上条升为 canonical，其余两份经核对不该留）。该目录挂在 agent 自建的 `business-operations/` 下，其 `SKILL.md` 的 frontmatter `name` 也叫 `listing-catalog`，与软链到共享 clone 的 canonical `listing-catalog` **同名打架**；且它是 canonical 的**过期分叉**（缺 canonical 后来加的 §`Products 商品` 默认视图字段，另自行加了「主图更换子流程」，正文还残留字面 `\n` 转义），本就该随 canonical 走而不是就地分叉。
  - `references/feishu-sync-conflicts.md` **不提升、归档**——经核对该文**机制与处置全是编的**：它把「多维表格的内容已经变了 / 字段被改过」当成「飞书自动同步工具」的行为，实则这句话是**我们自己 ECS 后端** Etsy listing 核对同步的 409 文案；真实判据是**按 listingId 现查记录、逐个比对待写字段当前值是否仍等于核对时缓存的值**（防止用几天前抓到的 Etsy 值盖掉这期间的人工修改），是**值**层面的乐观并发闸，与该文断言的「对比字段定义 / 字段名类型选项做 field list diff」无关。故其三条「根因」（自定义字段名如 `售价 (HKD)` 不匹配标准 schema / 迁移遗留字段定义 / 新增字段被检测到）全部不成立，「修复选项 A：在飞书 Base 同步设置里重置或忽略字段冲突」更是不存在的功能；照它诊断会让 bot 对着用户笃定地给出假根因和假操作步骤。真实的 409 误报根因（tags / materials 分词拼接形态 vs 单元格原文整串比对）已在服务端 v0.6.0.36 root-cause 并修掉。该文唯一站得住的一点是「用户说没改不是撒谎、别连续多轮追问用户改了什么」——但正确处置是**重跑核对刷新缓存**，与该文给的路径完全不同，故不作为文档保留。（补上服务端 v0.6.10.22 上线时欠的 bot 侧一半）**：新增 `orders-customers/references/etsy-order-message-tool.md`——店主在飞书里给出订单号 + 逐字定稿消息文本后，Hermes 调 `POST /api/hermes/etsy-dm/order-message`（per-tenant 派生令牌），店主机器上的浏览器插件（≥0.5.52）在 Etsy 订单页 New / Completed 两个页签按订单号定位订单卡、点行内聊天 icon、填入并**代为发送**，结果经飞书回执。**修的问题**：服务端与插件早已上线，但网关技能从没注册这个工具，bot 手里只有按会话发的 `etsy-reply-draft-tool`，于是店主给了订单号还被反问「缺这个订单对应的买家会话信息」。现在 SKILL.md 索引表 / 模式 C 第 5 步 / §写入前的硬性约束、`platforms/etsy.md` §自动化边界、skill `description` 触发词都按「有会话→填回复框、只有订单号→按订单号代发」明确二选一，并写死**不得向店主索要买家会话信息**。红线：只有店主逐字确认过的文本才调、一次定稿只调一次、暂存超时或报错**绝不盲目重投**（宁可漏发也不双发）、`409 ORDER_MESSAGE_ALREADY_DISPATCHED` 一律等飞书回执不重投；错误码（订单号格式 400 / 超长 400 / 在途 409 / 满员 409 / 插件未装 409 / 版本 <0.5.52 426 / 停服 403）逐条给了处置。`buyerName` 标为「能给就给」——它是插件侧防发错人的收件人校验闸。
- **Etsy 站内信「飞书定稿 → 插件填入回复框」工具接入 `orders-customers`**：新增 `orders-customers/references/etsy-reply-draft-tool.md`——店主在飞书里跟店长讨论定稿站内信回复后，Hermes 调服务器工具（`POST /api/hermes/etsy-dm/conversations` 读会话上下文 + `POST /api/hermes/etsy-dm/reply-draft` 暂存草稿，per-tenant 派生令牌），店主机器上的浏览器插件（≥0.5.45）自动打开对应会话把草稿填进回复框，**发送仍由店主手动点击**。SKILL.md 模式 C 第 5 步与 `platforms/etsy.md` §自动化边界同步放宽为「可填入、不发送」（服务端 yanggedianzhang v0.6.10.8）。定稿才暂存、同会话重投即修订、错误码（多命中 409 / 未同步 404 / 插件版本 426）逐条给了处置。
- **上游 Mac mini 本地热修：发货后必须回填平台后台，否则这单不算完（orders-customers 履约约束）**：fublessings 部署机的共享 clone 上曾就地（未提交）给 `order-fulfillment-sop.md` 阶段 5 加过两条——拿到快递单号后要提醒用户把单号回填到 Etsy 后台对应订单、核对承运信息 / 发货确认是否已提交，未填完前这单仍算有一个未完成待办。**修的问题**：Base 里 `状态 = 已发货` 不等于 Etsy 后台已发货，本 skill 又明确不替用户在后台标记发货（契约 #11），中间这段真空此前没人跟，订单会在「我们这边完事了」的假象里收尾。该热修本地未进 git、下次 `ecommerce-stack update` 会被覆盖丢失，现固化进 canonical 仓库，并**按多平台架构下沉**：热修原文写的是「如果目标平台是 Etsy…」这种条件句，而 `platforms/platform-presets.md` 把 `order-fulfillment-sop.md` 列为不得写平台差异的流程逻辑文件。故拆成两层——core SOP 阶段 5 的检查项 / 完成条件只留**平台中性**的「回填到平台后台 + 提交平台发货确认，入口与核对项见平台 preset §自动化边界」（回填后台这件事对小红书等平台同样成立，其 preset #11 亦已写明不替用户发货 / 改快递单号，故中性化后覆盖面严格大于原热修）；Etsy 专属细节（回填到 Etsy 后台对应订单、核对承运信息 / 发货确认、未提交则继续作为最后一个待办）落进 `platforms/etsy.md` 新增 §发货回填，契约 #11 补指针。
- **上游 Mac mini 本地热修：过期未发 pin 不许自己顺延（pinterest-autopin 硬约束）**：fublessings 部署机上曾就地（未提交）加过一条红线——过期未发的 pin（`自动发布=true`+`状态∈{待发,已批准}`+计划时间<now）**先问用户要不要改回近几天补发，不主动往后推一两周**，并记了用户偏好「积压过期 pin 应尽快补发」。该热修本地未进 git、下次 `ecommerce-stack update` 会被覆盖丢失，现固化进 canonical SKILL.md 硬约束（含"读 `事件日志` 排除租约超时/失败重复行"），与模式 E 第 3 步互为强调。

### 重构
- **CLI 脚本去重：抽出 `scripts/lib/env.sh` + `scripts/lib/stack_common.py`**（架构评审候选 C4）。旧 `etsy-* → ecommerce-*` 环境变量兼容映射此前逐字复制在 `install.sh` / `scripts/etsy-stack` / `scripts/check-update.sh` 三处；现由 `scripts/lib/env.sh` 作单一事实源，`etsy-stack` 与 `check-update.sh` 顺软链定位真实脚本目录后 source 之（`install.sh` 是 `curl|bash` 引导、clone 前运行无法 source，保留同款副本 + 同步提示注释）。`list` 与 `doctor` 子命令此前各自内联「加载 manifest + `managed = skills ∪ {shared}` + 枚举非托管条目」的 Python，现统一 import `scripts/lib/stack_common.py`（经 `PYTHONPATH=$INSTALL_DIR/scripts/lib`），消除两者对「什么算托管」产生分歧的隐患。纯脚本重构，行为不变。
- **删除 `shared/ethos.md`，4 条经营原则内联进 `shared/preamble.md` §经营原则**（架构评审候选 C6）。ethos.md 仅 35 行、且 preamble 已有一行悬空指针；内联后经营原则随每个 skill 都读的 bootstrap 到达，少一次运行时跳转。`shared/tools-architecture.md` 两处引用改指 `preamble.md §经营原则`，README 文件树同步删行（CHANGELOG 历史条目保留不改）。

### 变更
- **清理废弃的本地 Playwright 路径遗留**：(1) 删除 `spikes/etsy-dm/`（Etsy 私信命脉 spike，验 CDP 接管 + 邮件通知，已随插件路径上线 PR#72/#74 完成使命，仓库零引用）；(2) 删除 `pinterest-autopin/references/patches/pinterest-video-pin-support-a5ccaec.patch`（打给早已移除的本地 `publish_playwright.js` 发布工具的补丁；模式 C/D 全走 ECS dispatch + 浏览器插件，该本地 Playwright 路线整体废弃）；(3) 移除 `install.sh` 里给 `trend-radar` 装 `playwright chromium` 的残留行（trend-radar 已改 ECS 只读拉取，`scripts` 无 Playwright 依赖）。本机 `~/Library/Caches/ms-playwright` 缓存可随之清理。
- **`trend-radar` 采集上收到管理员浏览器插件，skill 不再本机 Chrome 抓取**：热词采集统一由「管理员趋势采集插件」（`admin-trend-extension`，装在运营方登录态浏览器）完成、回传 ECS 上的 trend-radar 服务；`trend-radar` skill 改为**只从服务读取**。彻底删除本机 Playwright 抓取（`scripts/sources/` 全部数据源、`sources` DataSource 合约、`SERPAPI_KEY` / `*_PROFILE` / `*_CDP_PORT` 登录态依赖、截图/HTML 快照证据、parser / url-builder 单测与 fixtures），移除 `playwright` 依赖。新命令：`trend-fetch pull [--geo]` 从服务 `/latest` 拉回各平台已采热词、落成同结构 per-source JSON（`fit-report` 完全不变，继续读当天目录的 per-source JSON）；旧的 `trend-fetch <source>`（`google-trends` / `pinterest-trends` / `erank-trend-buzz` …）已移除。新增环境变量 `TREND_RADAR_TOKEN`（必需）/ `TREND_RADAR_BASE_URL`（默认公网代理 `https://yanggedianzhang.com/trend-radar`）。`latest.json` 语义从「最后一个 source 的副本」变为「服务端合并总览（revision / runs / 跨平台合并 items）」；同步更新 `business-knowledge/references/trend-radar-intake.md` 对 latest.json 的描述（消费逻辑不变：仍只用 `generated_at` 做新鲜度闸、建卡走 fit-report）。SKILL.md / output-schema.md 同步重写，删除 `source-guide.md`。

### 修复
- **Pinterest Mode B 边界与真实 dispatch 能力对齐**：`pinterest-autopin` 明确模式 B 只是 Hermes 内容合同，后端只校验、传递和记录已确认的 `标题` / `描述` / `Alt Text (EN)` / `链接` / `Board (Pinterest)`，缺字段 fail-closed，不生成、不改写、不补全文案；同步修正自动发布前置检查必须包含 `描述`，并把 `ECS job ID` / `外部队列 ID`、`执行锁` / `执行锁 (lock_token)` 的字段别名和多素材 `assetFileTokens` / `altTexts` 能力写回 schema 与发布流文档，避免 Hermes 继续按旧单图/旧列名理解系统。
- **Hermes 飞书直聊 Base / 图片工具边界对齐**：`listing-catalog` 与 `assets-library` 明确在 Hermes 飞书直聊中优先走后端只读 `record-search` 查店铺总 Base，`attachments[].assetUrl` 可直接作为真实图片输入，不再要求用户重复上传；`tenantId` 由当前 profile / 后端工具注入，不向用户索要或自行编造。`image-synth` 增加运行时工具 gate：未接入 `terminal` / `execute_code` / 后端图片工具时硬停在 prompt/brief，不假装生图或把工具缺失包装成用户输入问题。
- **`listing-catalog` 字段名对齐为 `SEO 关键词`**：商品表 schema 与 listing 模板统一使用 `SEO 关键词`，小红书录入说明也改指向同名字段，避免同一列在不同文档里出现 `SEO / 搜索关键词` 和 `SEO 关键词` 两种写法。
- **清理退休 `video-assembly` 残留引用**：历史发布说明里与当前 stack 不再匹配的 `video-assembly` 计数和能力引用已移除，避免读者误以为该模块仍在当前 skill bundle 中。
- **统一 `Orders 订单` / `Customers 客户` 字段名（跨 orders-customers / logistics-tracking / 小红书 preset 对齐到 base-schema canonical）**：审计发现 `logistics-tracking` 回写订单表用的是自造的 `物流状态` / `物流签收日期`（还带「字段不存在就先建」），而 canonical schema 只有 `状态`（含 `已签收` 枚举值）+ `跟踪号` / `快递公司` / `发货日期`，且压根没有「实际签收日期」字段——SOP §5 算 `30天复购跟进日期 = 签收日 + 30天` 引用的「签收日」无处落库。修法：(1) `base-schema.md` 新增 canonical `签收日期`（实际 delivered 日，以 `track query` 签收事实回填、同步置 `状态=已签收`）；(2) `logistics-tracking/SKILL.md` 回写收口到 `状态`+`签收日期`，删自造字段名与「先建」；(3) `order-fulfillment-sop.md` §5「签收日」指向 `签收日期` 字段；(4) 小红书 preset `售后记录 JSON` → `小红书售后记录 JSON`（补前缀对齐 schema 定义）；(5) `30天复购跟进日期` 描述改为 `= 签收日期 + 30 天`。纯文档对齐，无运行时代码改动。
- **统一 `社媒发布队列` schema（跨 5 个 skill 对齐到 publish-composer 目标态）**：审计发现 Pinterest + social-publisher 落后于已部署的 ECS dispatch 实际契约（dispatch 真扫 `状态 = 已批准`），且 Pinterest 自身三处自相矛盾。统一全栈：(1) 状态枚举一律用 `草稿 / 待审 / 已批准 / 发布中 / 已发 / 失败 / 跳过 / 手动已发`，废弃旧 `待发 / 待复核 / 重试`（重试改为 `失败→发布中` 转移）；(2) `关联素材` 一律指向 `Asset Variants 派生素材` 变体（非 canonical 原图），修正 pin-queue-base-schema 与 pin-composition 旧指向；(3) `外部队列 ID` → `ECS job ID`（含 publish-composer/platform-publishing-model 遗漏处）；(4) 补结构化 `失败原因分类`；(5) 去掉 Pinterest 枚举外的 `测试中` 状态值，改 `发布中` + 备注 `待测试确认`；(6) social-publisher 状态机整段重写为 owner 同款 + 补人工「发这条」快路说明。改动文件：pinterest-autopin（SKILL + pin-composition + pin-queue-base-schema + publishing-flow）/ social-publisher（SKILL + adapter-registry + publishing-queue-contract）/ publish-composer（platform-publishing-model）。纯文档对齐，无运行时代码改动。

### 新增
- **Pinterest 状态查询与排障（pinterest-autopin 模式 E）——堵住 bot 拿 Mac mini cron 脑补发布状态的坑**：此前 skill 只有模式 A/B/C/D（接入 / 组 pin / 手动发 / 开自动发），**没有「用户问'发成功没 / 为什么没发'时怎么答」的路径**。实测事故：用户问 fublessings bot 自动 Pinterest 发布是否成功，bot 因无指令可循，抓了它唯一能看到的、**已在切 ECS 时被有意暂停**的 Mac mini 旧发布 cron（`d99651079542`），加用户一句旧吐槽，**编出「7/4 被你暂停了、一直没恢复」的假因果**——而真实的 ECS dispatch 一直在跑、pin 只是没到排期点。本次加**模式 E「状态查询与排障」**：三条铁律（① 自动发布状态唯一真相源 = 店铺总 Base `社媒发布队列` 行的 `状态`/`自动发布`/`计划发布时间`/`发布 URL`/`事件日志`；② 绝不用 Mac mini cron / Hermes 本地定时器推断发布状态，自动发布跑在 Hermes 看不到的 ECS dispatch，旧 cron 的 `paused` 与发布是否工作无关；③ 无 Base 证据不编因果）+ 逐状态判读表（`待发`/`已批准`+`自动发布=true`=排队等到点、未来时间=没发正常；`自动发布=false`=没进通道；`发布中`/`已发`/`失败` 各自判读）+ 「到点还没发」四步核查（是否进通道 → 时间是否到点 / 可解析 → `事件日志` 有无 dispatch 跳过·失败 → 都正常则归运维查 ECS/插件，不自下「被暂停」结论）+ 「不基于误判改排期」红线。SKILL 描述加第 (5) 种触发、`四种执行模式`→`五种`、硬约束加「不用 cron 推断发布状态」一条。纯文档，无运行时代码改动。
- **Pinterest 开启无人值守自动发布（pinterest-autopin 模式 D + social-publisher 对齐 dispatch 实际行为）**：此前 skill 只教 Hermes「手动发某条」（模式 C：亲自建 test job → 人工 confirm-publish），完全没有「把行交给 ECS dispatch 无人值守发」的工作流——用户让 Hermes「开启自动发布」时它无从下手。本次给 `pinterest-autopin` 加**模式 D「开启自动发布」**：Hermes 不亲自调发布端点，只用 `lark-base` 把已审核的行标成 dispatch 合格候选（`自动发布=true`（复选框）+ `状态=已批准` + `计划发布时间`（留空=尽快 / 填未来=排期）），交给**已在 yanggedianzhang 生产常驻运行的 ECS dispatch**（`PUBLISH_DISPATCH_POLL_MS` 已配，约 60s 一轮）自动建 publish job、浏览器插件真发、结果回写。SKILL 描述 / 入口守卫 / 硬约束 / 协作章节同步加模式 D；`publishing-flow.md` 新增「自动发布路径」章节（谁做什么图 + dispatch 合格条件表 + `计划发布时间` 格式坑 + 建表列校验）；`pin-queue-base-schema.md` 补 `自动发布` / `计划发布时间` 取值约定 + `Pinterest 自动发布` 视图。
- **修正 social-publisher / pinterest-autopin 落后于代码的「人工确认闸」声明**：文档多处写「v1 dispatch 不自动 confirm-publish、建 test job 停在人工目视确认闸」，但服务端 dispatch 实际是**直接建 `ready_for_publish` publish job、无逐条人工确认闸**（合格行到点即真发）。据用户明确决策（无人值守直发）把 `social-publisher`（SKILL 开篇工具架构段 + 模式 C + adapter-registry eval + publishing-queue-contract）统一改成：dispatch 直发、人工把关点前移到「标 `自动发布=true`」那一步；并把「dispatch 默认 dormant」补注「yanggedianzhang 生产已开启」，避免 Hermes 误以为自动发布不可用而拒绝。
- **标注 `外部队列 ID` vs `ECS job ID` 运行时命名漂移（阻塞新租户自动发布的坑）**：上一条 CHANGELOG「统一社媒发布队列 schema」把 job id 列文档名从 `外部队列 ID` 改成 `ECS job ID`，但 ECS dispatch 运行时（`PUBLISH_REQUIRED_FIELDS` schema 守卫）仍**逐字要求 `外部队列 ID`**，缺列即 fail-closed 跳过整个租户。已在 `pin-queue-base-schema.md` 与 `publishing-flow.md` 显著标注：建表 / 补列必须用 dispatch 运行时列名 `外部队列 ID`（已跑通 dispatch 的租户其表已对；新开通按文档名建表会踩坑）。根治（后端接受双名 or 文档全量回退）另行跟踪。
- **`orders-customers` 支持订单原币 + 核算币种 + 实际运费成本**：`Orders 订单` 辅助字段新增 `订单币种`、`核算币种`、`订单汇率`、`总金额(核算币种)`、`实际运费成本`，让 Etsy HKD / USD 收款与 CNY 采购、物流成本可以保留原始金额同时统一做利润和客户累计金额核算；履约 SOP 明确 `实际运费成本` 只按物流面单 / 打单系统 / 物流商账单证据填写，不能用买家支付运费或估算值代替。`Customers 客户.累计金额`、本月视图和 VIP 阈值比较同步改为优先使用同一核算币种口径。
- **image-brief 接入 BRAND_MARKETING + MARKETING_PLATFORM（视觉分层裁决阶梯 + §C 跨平台场景源）**：审查发现 `image-brief` 完全没引 `BRAND_MARKETING.md`、`MARKETING_PLATFORM.md` 只当兜底窄用。补全三处：(1) `image-brief` 依赖表加 `BRAND_MARKETING`（第 4 章视觉铁律 / 第 5 章红线喂 §B Mood、第 1/2/3 章人群·情感触点·场景喂 §C Lifestyle）+ 明确 `MARKETING_PLATFORM §1.2` 视觉规范喂 §A/§B；新增**四级视觉冲突裁决阶梯**（BRAND 视觉禁区 veto > BRAND_MARKETING 红线 / 铁律 > MARKETING_PLATFORM 平台执行 > 平台 preset，"宪法不变语言变"）；§C Lifestyle 场景源按平台分流（Etsy 礼物词库 ⊕ BRAND_MARKETING，非 Etsy 以 BRAND_MARKETING 人群×触点×场景为主，补上礼物词库 Etsy 专属导致的非-Etsy 平台 §C 缺口）。(2) `publish-composer`：品牌接地气文案主权归 adapter，composer 仅在目标平台无 live adapter（小红书 staged / IG / TikTok）时兜底写文案（读三份品牌文档，DEGRADE），`depends-on` 加 `shop-foundation`。(3) `dependency-protocol` 矩阵加 `image-brief` 列；修正 pinterest `BRAND_MARKETING` / `MARKETING_PLATFORM` `SKIP→BLOCK`（对齐其前置就绪检查实际 gate 行为）。纯文档对齐，无运行时代码改动。
- **Base 写穿不变量（single source of truth + 飞书链接回执）**：在 `shared/store-base-architecture.md` 新增「Base 写穿不变量」契约——任何对店铺总 Base 承载对象的新增/改/删，在真正写进 Base 前都算「未完成」；落库与用户确认同一 turn 收口，写完必须带一条可点击飞书 Base 链接的回执（拿不到深链退店铺总 Base 链接，彻底拿不到则如实标「已写入但暂无链接」+提示补 `docs/store-base.md`），写失败如实说、不许用「已写入」口吻收尾；附反模式清单 + 「对话 vs Base 分歧以 Base 为准」。`shared/preamble.md` §写入前的通用约束同步把约束从 workspace 文件扩展到 Base 记录并指向该契约。6 个直接写 Base 的 skill（listing-catalog / orders-customers / supplier-foundation / assets-library / business-knowledge / publish-composer）写入约束段 + 收口步骤行内加固，杜绝「对话里答应了改动、Base 没动」。
- **Base 写穿回执补全链接构造配方 + 覆盖收口到全部写 Base 的 skill**：`shared/store-base-architecture.md` §Base 写穿不变量的「写后回执」补一段**具体链接构造配方**（消除 agent 因不知怎么拼而跳过链接）——默认走零副作用的表/视图深链 `…/base/{base_token}?table={table_id}`（配了默认视图再拼 `&view=`），要精确定位到改动那一行时才升级到 `lark-cli base +record-share-link-create`（一次写操作、扩分享面，非每次都调），两者都拿不到退店铺总 Base 首页链接。审计发现 5 个直接写 `社媒发布队列` / 供应商表的 skill 缺回执链接指针（pinterest-autopin / xiaohongshu-autopost 连写穿不变量引用都没有），逐一补齐：`pinterest-autopin`（组 pin / 模式 C 回写 / 模式 D 标自动发布，模式 E 只读除外）、`xiaohongshu-autopost`、`publish-metrics`、`supplier-foundation` 各在「写入前的硬性约束」加写穿不变量引用 + 「回执必须含可点击飞书链接」；`assets-library` 原已覆盖。至此全部会写 Base 的 skill 一致带回执链接。纯文档对齐，无运行时代码改动。
- **T9 publish-metrics（发布结果回收闭环 / 反馈层）**：新建 `publish-metrics` skill + `社媒发布队列` metrics 列分组（⑥：曝光/点击/保存/互动/转化/指标采集时间/数据来源，见 publish-metrics/references/metrics-schema.md）。三模式：建指标列 / 回收录入 / 复盘 rollup（按变体·文案·SKU·平台聚合喂回 publish-composer）。只读发布结果 + 写 metrics 列，不碰内容/执行状态列、不重新发布；**拿不到指标留空标待补、绝不编数字，每条标数据来源**。补上工作流轴「发布后」缺口，让 composer 不再盲选素材文案。注册 manifest + README + dependency-protocol；TODOS 该项标完成。

### 重构
- **T7 pinterest-autopin 退纯 adapter（对齐目标态）**：老 skill 对齐到 xiaohongshu-autopost 同款 adapter 形态——平台专属字段走 `PinterestExt` typed schema（board_id/alt_text/dominant_color，对齐 pin-queue-base-schema 列）；发布图引用 `Asset Variants 派生素材`（2:3 变体）而非 raw `Assets 素材池`，**裁切/清理移交 assets-library 模式 E**（D-A8，去掉本 skill 的 image-processing 工具链）；删「自动发布 cron / backlog 恢复」（归 ECS dispatch T5）；description / 依赖表 / Mode B / 协作段 / 对外接口同步。
- **T8 路由 eval（adapter-registry）**：新增「路由决策树 + 10 条 eval 场景」（输入 intent → 期望路由/结果），覆盖 enabled/staged/planned 分流、自动 vs 手动、dispatch 避让/dormant、typed 校验、变体引用、插件未装降级。运行时实现+测试在 ECS dispatch（78+291 单测）；本节是可审计 spec 供 skill 侧对齐 + 后续真 eval。
- **T6 social-publisher 收成薄触发（对齐 T5 ECS dispatch 已落地）**：发布编排硬核（自动巡检 / 单写者锁 / 重试退避 / 死信 / 结果回写）已落到 ECS 常驻控制面（yanggedianzhang publish dispatch，dormant-by-default），`social-publisher` 不再在 Hermes 手搓巡检 / 锁 / 定时器。skill 退成薄触发四件事：配置 adapter registry / 人工按需发布（模式 B）/ confirm-publish 人工闸 / 对账（模式 D）。模式 C「自动发布巡检」改写为「自动发布 = ECS dispatch，本 skill 不再手搓」；人工发布占用规则加「与 dispatch 避让」（行已锁 / 发布中则让位）；Mode A 去掉「Hermes 侧建 cron」、改为「运维开 ECS dispatch」。同步更新 description / publishing-queue-contract.md（占用规则 + 自动筛选归 dispatch）/ shared/tools-architecture.md 落地现状表（+发布编排已上收 ECS 行）。

### 新增
- **小红书发布契约就绪（staged，未对外开放）**：后端三件就绪（服务器工具 `/api/tools/xiaohongshu/jobs` + `/confirm-publish`、插件 `xiaohongshu` capability、服务端热下发笔记 recipe），新增 [`xiaohongshu-autopost/references/publishing-flow.md`](xiaohongshu-autopost/references/publishing-flow.md)（镜像 pinterest 三层契约，换笔记字段 title/body/topics/coverCaption/noteType/images/link）。**但小红书自动发布尚未对外开放**：adapter 状态 = `staged`，**不 enabled、不对真实租户跑真发**，当前只组草稿 + 人工发布清单 + 人工回填对账；test → confirm-publish → final 真实路径契约就绪但"只读不跑"。对外放行（产品侧批准）后把 adapter-registry 小红书行改 `enabled` 一处开关即解锁。adapter-registry / social-publisher（模式 A/B 路由）/ README / dependency-protocol / platform-config / publish-composer 的小红书状态统一为 staged。

### 重构
- **社媒发布栈目标态架构落地（plan-eng-review + Codex 敲定，D-A1~D-A8）**：把素材+生产+发布整理成「基座（名词 owner）/ 工作流（动词）/ 平台（唯一变动面）」三轴，干净支持多平台。
  - **T1 AssetVariant**：`assets-library` 新增 `Asset Variants 派生素材` 表，canonical 成品与平台发布副本（裁切/封面/清理）分离；清理/派生单点在 assets-library，下游只引用。
  - **T2 PublishIntent 契约**：`社媒发布队列` 升级为完整契约——per-platform 语义、身份维度（平台/账号/品牌线/地区语言）、四组写者归属 + 状态机&转移权限&事件日志、平台专属走每平台 **typed extension**（弃 `平台字段 JSON` 自由块）、capability 细化、执行器（插件↔ECS）契约。
  - **T10 变体工厂**：`assets-library` 加模式 E「按平台规格派生变体」+ 明确「收集进池」为其唯一职责；解开旧「不替用户裁切」硬约束（开机械/模板化派生例外，新创意构图仍委托 image-synth）。
  - **T11 小红书 adapter**：新建 `xiaohongshu-autopost`（同 pinterest-autopin 三层范式，`XiaohongshuExt` typed schema，执行 gated：服务器工具+插件 capability+笔记 recipe 就绪前只出草稿+人工清单）；注册进 adapter-registry + manifest + README。
  - **T4 改名 `content-asset-pool` → `publish-composer`**：收窄为纯发布编排（组 PublishIntent + 拥有发布队列），把收集/清理/拥有素材池三职责移交 assets-library；移除 ingestion/清理类 reference（scan-and-dedupe / ai-sanitization-policy / state-model）；旧名在描述中保留作路由兼容，install.sh `retired` 加 `content-asset-pool` 清旧软链；全仓指针、`shared/store-base-architecture.md`/`preamble.md` 表所有权、README 同步更新。
  - **T3 新建 `image-brief`（图片方案设计 owner）**：把创意 brief 从 `assets-library` 模式 D 抽出来成独立 skill（D-A2 防 god-object）——平台感知 brief（§A 槽位/§B Mood/§C 镜头清单），分叉到人工拍摄 / image-synth / 已有素材。`shoot-brief-template.md` → `image-brief/references/brief-template.md`；assets-library 模式 D 删除（降为「→ 已移交 image-brief」重定向，frontmatter 五→四种触发），保留 `商品/{SKU}_shoot-brief.md` artifact 契约不变（绞杀者式迁移，image-synth 深层 §B/§C 引用不动）；image-synth depends-on + brief 源、listing-catalog step 10 反向触发、dependency-protocol 指针同步改到 image-brief；注册 manifest + README。
- `listing-catalog/references`：**Etsy preset 按平台分组 + 收敛为长期有效原则**。
  - **分组**：原 `references/` 平铺混了引擎层与平台层，且 Etsy 一个平台铺了 4 个互相循环引用的文件（`etsy-seo.md` / `gift-scenario.md` / `holiday-calendar.md` / `erank-research.md` 共 733 行）。现新增 `references/platforms/` 一层，把平台 preset 与引擎层（`base-schema.md` / `business-knowledge-lookup.md` / `input-checklist.md`）分离；4 个 Etsy 文件合并为单文件 `platforms/etsy.md`，`xiaohongshu-commerce.md` → `platforms/xiaohongshu.md`。**新平台扩展 = 往 `platforms/` 丢一个 `{平台}.md`**。
  - **精简**：`platforms/etsy.md` 进一步从合并后的 ~290 行收敛到 **~68 行的原则级文档**——只留「Etsy 是什么（搜索驱动的礼物市场等不变事实）+ 要填哪些参数 + 每个参数的总原则」。剔除所有随时间变化的内容（具体节日日期表、eRank 搜索量/竞争阈值与界面流程、当前热词）与固化套路（description 段 1-7 模板、客单价档分档表、13 tag 数字配额、礼物场景 5 问脚本 Q1-Q5、title 占位公式）。
  - **联动**：`SKILL.md` step 5/5.5/7/9/10 同步从「客单价档 / 5 问 / title 公式 / 段 3 双小段 / eRank 节点编号」降为原则级表述；全仓 ~13 处指针更新到新路径与新小节名（input-checklist / base-schema / business-knowledge-lookup / listing-template + `shared/platform-config.md` / `assets-library` / `image-synth` / `shop-foundation` 模板 / `business-knowledge/seeds`）。grep 验证无旧文件名 / 旧小节名残留死链。
  - **去固化（延伸）**：`assets/listing-template.md` 的描述段从固定「段 1-段 7 分别写什么」改为「不固定段序 + 要素清单」；跨 skill 的「4 类礼物词库 + description 段 3」交接措辞统一降为「礼物词库（受众/场景/节日/包装）+ description 礼物/使用语境」（动 `assets-library` SKILL.md / shoot-brief-template / etsy-listing-photo-slots、`image-synth` SKILL.md）。历史设计文档 `assets-library/PLAN-MODE.md` 按惯例保留原貌不改写。
- `orders-customers/references`：**平台 preset 按 `platforms/` 分组，对齐 `listing-catalog` 的跨 skill 约定**。三个 preset 文件迁入 `references/platforms/` 并去掉 `-orders` 后缀（命名对齐 `platforms/<平台>.md`）：`etsy-orders.md` → `platforms/etsy.md`、`xiaohongshu-orders.md` → `platforms/xiaohongshu.md`、契约文件 `platform-presets.md` → `platforms/platform-presets.md`。全仓指针更新到新路径（`orders-customers/SKILL.md`、`references/base-schema.md` / `order-handling.md` / `order-fulfillment-sop.md`、迁入文件内部的互引、`shared/platform-config.md`、`shop-foundation/assets/COMMERCE_PLATFORM_template.md`），并修掉 `platform-presets.md` 因下沉一层而失配的 `../../shared/` → `../../../shared/` 相对路径；grep 验证无旧文件名 / 旧路径残留死链。**纯路径约定对齐，不改语义内容**——多平台架构本身（同批 `### 新增` 的 `orders-customers` 重构，PR #49）不动。

### 新增
- `orders-customers`：**重构为「平台中性核心 + 每平台 preset」的多平台架构**——把原本隐性当默认平台的 Etsy 抽成对等 preset，核心流程（SKILL 模式 / `order-handling.md` 客服骨架 / `order-fulfillment-sop.md` 履约阶段 / `base-schema.md` 通用字段 / `customer-tags.md` 标签体系）全部平台中性，平台差异（买家语言、订单号 / 买家标识解析、承诺发货时间来源、消息 / 售后入口、媒体限制、专属字段、价值标签阈值、自动化边界）下沉到 `references/platforms/<platform>.md`。新增 [`platform-presets.md`](orders-customers/references/platforms/platform-presets.md)（11 项 preset 契约 + 解析顺序 + 「加亚马逊只新增一个 preset、不动核心」步骤）和 [`etsy.md`](orders-customers/references/platforms/etsy.md)（Etsy 从内联抽出）；`xiaohongshu.md` 补契约对照表；`base-schema.md`「小红书字段」升级为通用「平台专属字段组」范式。`COMMERCE_PLATFORM_template.md` / `shared/platform-config.md` 的 Etsy 段补订单 preset 指针。

### 修
- `orders-customers`：随多平台重构一起修掉 7 处问题——(1) **主动消息触达机制说清楚**：skill 请求触发、不驻留后台定时器，四类主动消息（下单确认 / 临期发货 / 签收评价 / 30 天复购）靠待办视图 + 运营每日看 / Hermes cron 扫视图触达，不再写"提醒已创建"这种 runtime 给不了的承诺；(2) **接通 `logistics-tracking`**：签收 / delivered 状态以 `track` 查询为准（不自己猜、不去承运商网页查），跟踪号录入后交其纳入跟踪，依赖表 + SOP 阶段 5/6 补引用；(3) `base-schema.md` 补通用 `收件地区` 字段（此前只有小红书有，Etsy 目的地无处可落）；(4) 去冗余：删 `评价跟进状态`（与 `签收评价消息状态` 重叠），厘清 `优惠券发送状态` 从属 `30天复购消息状态`，同步更新视图；(5) `打包视频状态` 枚举对齐（`未录制` → `不适用`）；(6) description 补模式 D（履约检查）触发词；(7) `customer-tags.md` 的 `VIP` 金额 / `品牌相符` 长评阈值去掉 USD / 英文写死，改引用平台 preset（Etsy USD 300 / 英文、小红书 ¥800 / 中文），渠道类从标签清单移到 `首次接触渠道` 字段。
- `logistics-tracking`：新增**薄物流跟踪 skill**——让 Hermes agent 知道有个 `track` 命令（接后端常驻的 17TRACK 跟踪服务）用于查/录跨境物流（用户问"这单到哪了"→ `track query`；发货 → `track add`），覆盖 4px/燕文/云途等专线到签收。**本 skill 只是调用指引**：跟踪的正确性（按 key 限速 + 429 退避、`/getquota` 配额护栏 + 单轮上限、register 幂等、状态→中性枚举映射、TTL、每日轮询、变更流）全在**独立部署的后端 `track-service`**（ECS 常驻、零依赖 `node:sqlite`、绑 tailnet、SQLite 存状态），**不在本 markdown、不碰飞书 Base、不往 `Orders` 加字段**。务必带承运商码避免 17track auto-detect 撞号（**4px=190094**；踩过同号撞成无关旧单的坑）。注册进 [`etsy-stack.json`](etsy-stack.json)。设计经 `/plan-eng-review`（架构从"重 skill + Base 结构"**转向**"后端服务 + 薄 skill + CLI"——因共享 17TRACK key 的限速/配额必须单进程中心化收口、且 mini 是脆的 headful 机不宜承载）+ 17TRACK v2.2 实测 spike + 真实 4px 订单端到端验证（agent 调 `track` → 正确返回已签收轨迹，比网页 auto-detect 还准）。后端服务源码独立维护（非本 bundle），运维单独部署 `track` CLI 到运行机 `~/.local/bin/track`。
- `shared/tools-architecture.md`：**工具架构硬约束**——全 stack 硬约束「Hermes 思考，ECS 做事和连接，插件只在『无 API 又必须用租户登录态』时伸手」。定义三角色（ECS 控制面 / Hermes 大脑 / 浏览器插件）、加新工具的三级选型优先级（官方 API → 租户浏览器插件 → 反检测专用机，控制面恒在 ECS）、控制面·执行面分离、安全红线（per-tenant token fail-closed、token≠tenantId、密钥不进 Hermes / skill 目录 / 工作区、改鉴权前跑 Codex 独立审），并记录**落地现状与迁移**（image-synth 中心后端、pinterest-autopin 服务器控制面 + 浏览器插件均已上收 ECS；trend-radar 抓取仍在 mini 属过渡）。已批准例外：**lark-cli 飞书访问留在 Hermes 的 Mac mini**（租户自有身份 + 数据底座，不外溢到任何外部平台）。接进 [`shared/preamble.md`](shared/preamble.md) §工具架构 / README 仓库布局 / `etsy-stack.json` `toolsArchitecture`；5 个 tool skill（content-asset-pool / social-publisher / trend-radar / pinterest-autopin / image-synth）各加工具架构指针。

## [1.0.1] - 2026-06-26

### 修
- `pinterest-autopin`：把 Skill 说明从旧本地 `Pinterest-autopin` / Playwright / 独立 Chrome profile 方案切换为推荐架构：Hermes 只生成与判断，调用 `yanggedianzhang` 服务器 Pinterest tool；服务器做 job 状态机、鉴权、素材下载地址和结果回写；现有浏览器插件作为租户登录态执行器。
- `social-publisher` / `content-asset-pool` / `README.md`：同步 Pinterest adapter 边界，明确新发布路径是服务器控制面 + 现有浏览器插件，不再要求 Hermes/Mac mini 安装本地 Pinterest-autopin 工具。
- `install.sh` / `ecommerce-stack pinterest-tool`：安装时不再自动同步旧本地 Pinterest-autopin 工具；`pinterest-tool update` 默认拒绝执行，只保留 `PINTEREST_AUTOPIN_LEGACY_ALLOW=1` 的迁移排查入口。

## [1.0.0] - 2026-06-25

### 新增
- `image-synth`：**生图后端化 + 外部模型选型（GPT Image 2）**——image-synth 从「Hermes 自带生图」切换为调**中心后端生图服务**（`POST /image/generate`，默认 GPT Image 2 / OpenRouter）。新增三模型对比选型 harness（[`image-synth/scripts/`](image-synth/scripts/)：OpenRouter（Nano Banana Pro / GPT Image 2）+ 火山方舟（Seedream 4.5），预览不偷跑 / `--run` 真跑 / 真实成本记 `usage.cost` / 产出对比图 + 评分表，多图参照 + Seedream 最小像素自动抬尺寸），用真实店铺图实测两轮选定 GPT Image 2。后端为**薄控制面 wrap OpenRouter**（per-profile token 鉴权防伪造 / 按租户 reserve-commit-refund 配额账本 / model allowlist / idempotency 去重防双扣 / 隐私脱敏），独立仓库部署到 ECS（systemd + 绑 tailnet），经代理出境解 OpenAI 地域封锁 + `imggen-health` 探测「经代理打 OpenAI」→ 飞书告警。新增契约文档 [`image-synth/references/backend-image-gen-contract.md`](image-synth/references/backend-image-gen-contract.md)（skill ↔ 后端唯一对齐源）；SKILL.md 全部「Hermes 自带生图」引用（frontmatter / 架构 / 对外接口 / step 7 / 硬性约束）改调后端契约，看图（anchor / QA）仍用 Hermes `vision_analyze`。经 `/plan-eng-review` + Codex 评审（14 项安全/计费 hardening 全折入）。
- `shared/skill-prefs.md` + `shared/preamble.md`：新增**客户偏好覆盖层（skill-prefs）**——每客户在 `<workspace>/skill-prefs/<skill>.md` 叠加本 skill 的工作流 / 风格旋钮，不改 skill 本体、不 fork。覆盖层与引擎物理分离，`ecommerce-stack update` 只换引擎不碰偏好，**升级零冲突 / 零 merge**；失配偏好按依赖降级协议报 `⚠️ DEGRADE`。品牌语气 / 店铺事实 / 平台规则仍走 BRAND/SHOP/COMMERCE_PLATFORM，安全 / QA 闸不可被覆盖。
- `shared/preamble.md`：新增**技能目录写入禁令**——agent 不得在 `~/.hermes/skills`（`$HERMES_SKILLS_DIR`）/ `~/.local/share/etsy-skills` 等共享技能目录新建 / 改写 skill（会污染全体客户并在升级时冲突）；客户专属知识走 `Knowledge Cards` / SHOP.md，通用能力产出「提拔建议」走 git。各 SKILL.md 的共享引导摘要同步加入「客户偏好」。
- `scripts/etsy-stack`：新增 `doctor [--quarantine]` 子命令——扫描技能目录里 manifest 之外的非托管条目（agent 自建 / 历史遗留）并可隔离到 `.quarantine/`，同时体检工作区 skill-prefs（标记目标 skill 已不在 manifest 的失配文件）；`list` 一并列出非托管条目；`init` 现在脚手架 `skill-prefs/` 目录与 README。
- `shared/store-base-architecture.md`：新增 one-shop-one-base 数据架构契约，默认一个店铺一个飞书多维表格 Base、业务对象拆成 Products / SKUs / Assets / Publishing Queue / Pinterest Queue / Orders / Customers / Suppliers / Knowledge Cards 等表；明确 SKU 不因迁移改名、旧 Base 只作迁移期 fallback、旧表不自动删除。
- `stack 级`：从 Etsy 专用 skill 包泛化为电商平台通用栈，新增 `ecommerce-stack` 入口、`shared/platform-config.md` 平台配置契约和 `COMMERCE_PLATFORM.md` 基座模板；内置 Etsy / 小红书两个可选平台 preset，并保留旧 `etsy-stack` 命令与 `.etsy-workspace` 标记兼容。
- `business-knowledge` + `trend-radar`：**接通 trend-radar → Knowledge Cards 的本周热词 ingestion**——此前 trend-radar 文档单方面声称「business-knowledge 整理周报时检查 latest.json」，但 business-knowledge 侧零引用、handoff 未落实。新增 [`business-knowledge/references/trend-radar-intake.md`](business-knowledge/references/trend-radar-intake.md) ingestion 契约：weekly intake 读 `outputs/trend-radar/latest.json` + `latest-fit-report.md`（+ 同日 `fit-report.json` 结构化优先），把 `decision ∈ {可做, 观察}` 且有 `candidate_products` 店铺结合点的上升热词映射成 `Knowledge Cards`（`适用场景=listing`、热词进 `关键词标签`、`过期提醒日期` +30-60 天、未经人工确认默认 `watch`），并在每次 intake **顺手把过期热词卡置 `expired`**（补月度 health check 尚未实现的空缺）。沉淀后 `listing-catalog` step 5.6 按现有 lookup 自动浮出作参考——**不改 listing 流程、不把热词自动塞进 title/tags**（仅作参考；自动注入是另一条可选规则，本次未做）。配套：`business-knowledge/SKILL.md` 模式 A 加 step 4.5（纳入热词材料）+ 扩 step 8（趋势卡映射 / 过期清扫指向契约）+ 进入条件 / description / 外部材料源补 trend-radar；`trend-radar/references/output-schema.md` § 下游消费 改为指向 intake 契约，handoff 双向闭环。
- `business-knowledge` + `listing-catalog`：**Knowledge Cards 从「摘要提醒」升级为按类型分叉的「可执行 playbook」**——给卡片加 `卡片类型`（`方法论` / `趋势` / `选品` / `定位` / `观察`）单选作为下游消费的分叉闸：`方法论` 卡命中时下游**必须读 `知识页链接` 的 wiki 正文，并把其判断清单 / 改写模板 / 正反例 / 开头规则应用到产出**（不再只展示一句话摘要，解决「卡片在、wiki 也在、却没人读」导致知识沦为泛泛提醒的问题），其余类型一句话摘要够用。配套：[`base-schema.md`](business-knowledge/references/base-schema.md) 加字段 + §卡片类型与消费 gating 表（新卡必填、存量缺省按 `观察`）；[`card-extraction-rules.md`](business-knowledge/references/card-extraction-rules.md) 抽取必填字段与判定要点同步；[`knowledge-card-lookup.md`](business-knowledge/references/knowledge-card-lookup.md) 把「选中才读 wiki」改为按类型分叉（方法论强制读并应用，输出加 `card_type` / `playbook_applied`）；[`listing-catalog/SKILL.md`](listing-catalog/SKILL.md) step 5.6 / step 7 把 wiki 的标题自检清单当 title **审查闸**、开头规则当 description **结构约束**，与平台 SEO 硬规则冲突时方法论写法降为 **A/B 候选**不强行覆盖既有 title 公式；[`listing-catalog/references/business-knowledge-lookup.md`](listing-catalog/references/business-knowledge-lookup.md) 新增「方法论卡：读 wiki 并应用」执行段；`trend-radar-intake.md` 自动建的热词卡固定 `卡片类型=趋势`（薄索引，不触发强制读 wiki）。
- `business-knowledge`：**修复过期清扫只扫 trend-radar 来源的 bug**——此前 [`trend-radar-intake.md`](business-knowledge/references/trend-radar-intake.md) §过期清扫 只把 `来源` 含 `trend-radar` 的过期卡置 `expired`，导致周报 / 用户来源的季节卡（如父亲节窗口）过了 `过期提醒日期` 仍挂 `active/watch`、继续在 listing step 5.6 浮出。现把过期清扫抽到 [`card-extraction-rules.md`](business-knowledge/references/card-extraction-rules.md) §Expiry sweep（**source-agnostic**：任何带 `过期提醒日期` 的卡到期都置 `expired`，不再看来源），由 `business-knowledge/SKILL.md` 模式 A 新增 step 8.5 在每次 weekly intake 统一跑；trend-radar 热词卡仅作为被清扫的一类（`过期提醒日期 = 记录日期 + 45 天`）。
- `stack 级` + `business-knowledge` + `scripts/etsy-stack`：**两层租户架构 + 知识种子（Knowledge Seeds）**——确立「公共引擎 vs 租户个性化」两层模型（租户赢、不可覆盖闸门免谈），把方法论知识做成 **copy-on-init 种子**而非 live 共享层：admin 只发一个通用包，种子 `init` 时拷进租户 `knowledge/wiki/`、**拷完归租户、随便改**，运行时永远两层、零 drift。新增 [`business-knowledge/seeds/`](business-knowledge/seeds/)（`manifest.json` 带稳定 `seed_id` / `seed_hash` / `applicability` + 去品牌化首份种子 `etsy-title-description-gift-conversion.md`，自带 `卡片类型=方法论` card-spec frontmatter）；`scripts/etsy-stack` `init` 拷种子 wiki + 写 `knowledge/.seeds.json` provenance ledger（按 `seed_id` 幂等、绝不覆盖租户已改），`doctor` **只读**上报可采纳 / 已采纳 / 未登记种子 + hash provenance（未改 vs 已改），并加**去品牌化护栏**（`debrand_denylist` 命中即非零退出，可当 CI 闸）；[`business-knowledge/SKILL.md`](business-knowledge/SKILL.md) 加「种子卡登记」桥——种子 wiki 自带 card-spec，由 business-knowledge 提议建 Knowledge Card（diff 预览 + 确认），**登记后 listing lookup 才可达**（卡是入口、wiki 是正文）；[`shared/knowledge-seeds.md`](shared/knowledge-seeds.md) 记录两层冲突规则与「方法论是 evidence 非 instruction」执行边界归属，`shared/skill-prefs.md` 红线表纳入知识层。经 `/plan-eng-review` + Codex outside voice 评审：撤回过度设计的 sync-seeds / 刷新语义（列 NOT-in-scope），改 hash provenance、补 wiki+卡可达性、doctor 只读。

### 修复（礼物 / 节日场景调研限定 Etsy 平台）
- `listing-catalog`：把礼物场景调研（模式 B step 5.5）**从全平台强制收敛为 Etsy 平台专属**。该环节在 Etsy 还是特权默认平台时加入（强制、`礼物倾向` 通用必填、`gift-scenario.md`「永远跑」），stack 泛化为多平台后未同步加门槛，导致小红书等非 Etsy 平台也被强制走 5 问礼物调研、产出无处落地的礼物词库（小红书无礼物 tag 槽位），违反 `platform-config.md`「其他平台不能复用 Etsy 的 SEO 规则」。现加平台门槛——礼物 / 节日维度只在目标平台是 Etsy 时显现，不影响小红书及其他平台：
  - `shared/platform-config.md`：Etsy preset 参考清单补 `gift-scenario.md` + `holiday-calendar.md`；门槛句明确礼物 / 节日场景调研是 Etsy 专属，非 Etsy 整段跳过
  - `listing-catalog/SKILL.md`：step 5.5 标题改「(Etsy 专属，Etsy 下强制；非 Etsy 平台整段跳过)」+ 加非 Etsy 跳过分支；step 1 `礼物倾向` 改 Etsy 专属必填；step 5.6 输入、step 10 in-memory 现传的礼物词库标为 Etsy 条件项
  - `listing-catalog/references/gift-scenario.md`：标题改「Etsy 专属环节」+ 顶部加平台门槛框；「永远跑」改「Etsy 每条跑 / 非 Etsy 不跑」
  - `listing-catalog/references/input-checklist.md`：`礼物倾向` 标 Etsy 专属必填 + 加平台门槛说明
  - `listing-catalog/references/holiday-calendar.md`：顶部加 Etsy-only 平台门槛

### 变更（飞书 Base 表结构精简）
- `shared/store-base-architecture.md` + `shared/preamble.md`：**建库默认只开 4 张基础表**（`Products 商品` / `Orders 订单` / `Customers 客户` / `Suppliers 供应商`）；素材池、社媒发布队列、知识卡片、视频表等扩展表第一次用到对应 skill 时再按需补建，不在建库时一次性全开。
- `listing-catalog`：**`Products 商品` 与 `SKUs 变体` 合并为一张 `Products 商品` 表**——一行 = 一个可售 SKU，商品级故事 / 品类 / 分享链接与 SKU / 成本 / 售价 / 库存 / 平台商品 ID 同表共存；退役 `skus` 逻辑键，多变体用 `变体` 字段或单独变体行，SKU 编码不变。
- `content-asset-pool` / `social-publisher` / `pinterest-autopin`：**`Publishing Queue 发布任务` 与 `Pinterest Queue` 合并为一张 `社媒发布队列` 表**——所有平台（含 Pinterest pin）共用一张表，用 `平台` 字段区分，Pinterest pin 即 `平台 = Pinterest` 的行；不再单建 Pinterest 子队列表，发布成功 / 失败一次回写本行，旧 `pin_id` 并入 `任务 ID`、`Title (EN)` / `Link` / `pin_url` 等并入通用字段 `标题` / `链接` / `发布 URL`。
- 移除 `Ops Log 操作日志` 表：迁移 / 发布 / 异常追踪改由各表上的迁移字段（旧 Base / 旧 table_id / 迁移状态）与 `社媒发布队列` 状态机承载。

### 去品牌化 / 去平台特权
- `stack 级`：移除所有品牌专属内容，使其成为真正通用的电商平台运营技能包。删除 ~28 个品牌 / Etsy 专属的遗留嵌套运营 skill（listing-catalog 下的 Etsy listing 优化 / SEO / 媒体一致性 / 数字打印件、orders-customers 下的品牌客服 / 订单 / 履约 / 运单运营、pinterest-autopin 下的品牌 Pinterest 运营子 skill，以及 image-synth / trend-radar 的品牌运营层、独立的 social-media / productivity / devops 目录）——这些工作流已由顶层通用 skill 覆盖。
- `etsy-stack.json`：移除 `defaultPlatform: "etsy"` 特权默认平台。Etsy 与小红书并列为可选 preset，平台由 `COMMERCE_PLATFORM.md` 驱动；任何 skill 不再假定 Etsy。
- 各 skill / shared / 参考文档：清除残留品牌字样与单一品类专属示例（硬编码的默认内容配比、示例文案、品牌官网链接等），改为通用占位或品类无关示例；假定 Etsy 的措辞（如裸用「Etsy 店铺 URL」「Etsy Listing ID」）改为通用「店铺 URL」/「平台商品 ID（如 Etsy Listing ID）」。
- `listing-catalog`：修复历史 merge 遗留的悬空引用——恢复被丢弃的 `references/{etsy-seo,input-checklist,erank-research,business-knowledge-lookup,holiday-calendar}.md`（`etsy-seo` / `erank-research` 作为 Etsy preset 参考，其余为通用流程参考），并把通用流程参考里假定 Etsy 的措辞与单一品类示例改为平台 / 品类无关；修正 `distillation-brand.md` 指向 `../shop-foundation/references/`。全仓 markdown 链接已无悬空引用。
- `listing-catalog` / `orders-customers`：新增小红书上架与订单字段参考，覆盖标题、类目、封面图、轮播图、视频、笔记正文、话题、价格、库存、SKU、物流、售后、订单状态、买家留言等上架和履约需要的字段。
- `social-publisher`：新增社交媒体自动发布 skill，首期支持 Pinterest 发布队列、适配器注册和发布回写契约；小红书先作为手动发布 / 待适配平台进入同一平台配置模型，后续可按适配器扩展。
- `content-asset-pool`：新增跨平台素材发布池 skill，登记待发布图片 / 视频、生成不覆盖原图的发布副本，并用素材池 + 发布任务双表追踪 Pinterest、Instagram、小红书、TikTok、Etsy 等平台的入队和发布状态。
- `orders-customers`：新增订单履约 SOP，覆盖新订单到发货、签收跟进的阶段检查、证据要求、Base 推荐字段和卡住视图；明确只处理订单之后的履约流程，不加入 listing 创建 SOP。
- `shared`：新增 AI 发布图清理协议 `ai-image-sanitization.md`，只在最终 listing 图片和社媒待发布图片的发布副本上使用 `remove-ai-watermarks` 清 AI metadata / AI visible watermark；明确素材库 `待处理/`、`image-synth` 的 `ai_raw/` 和内部参考图不处理，`invisible` / `all` 因会重写像素需用户显式 opt-in。
- `etsy-stack`：新增 `ai-cleaner` 子命令，用于检查 / 安装 [wiltodelta/remove-ai-watermarks](https://github.com/wiltodelta/remove-ai-watermarks)。
- `assets-library`：素材库物理层新增 `营销/` 一级文件夹，专门存放社交媒体、广告、邮件、活动页等营销路径的发布素材和派生版本；同步更新目录结构、素材类型映射、命名公式、schema 边界，以及 `image-synth` 社媒图入库目标。
- `supplier-foundation`：新增供应商管理基座，维护店铺总 Base 内 `Suppliers 供应商` / `采购来源` 表，覆盖物料名称、店铺名称、商品链接、状态、选择理由、合适参数、淘汰原因，以及主用/备用/测试中/淘汰视图。
- `business-knowledge`：新增 optional memory foundation，维护 `<workspace>/knowledge/raw|weekly|wiki|briefs` markdown、店铺总 Base 内 `Knowledge Cards 知识卡片` 表、Knowledge Card lookup contract 和 Marketing Brief 持久化流程。
- `trend-radar`：重新加入趋势热词采集 skill（v0.1 — Google Trends）。用 Playwright headless chromium 采集 Google Trends trending now 页面的上升关键词，输出结构化 JSON（TrendItem[] + run 元数据包装）到 `<workspace>/outputs/trend-radar/`。AutoCLI 命令 `trend-fetch google-trends [--geo GEO]`。下游 business-knowledge 可消费 `latest.json` 作为 Knowledge Cards evidence。分类 exit codes（1=usage, 2=config, 3=network, 4=parse）。vitest 单元测试覆盖 parser / runner / URL builder。
- `trend-radar`：新增 Pinterest Trends 月度热词来源 `pinterest-trends` 和 `pinterest-chinese`。两个来源都采集 `trendsPreset=1` 的 monthly keywords，`pinterest-chinese` 额外带 `keywordsToInclude=chinese` 并只保留包含 `chinese` 的关键词，避免未登录通用预览污染结果；沿用现有 JSON 输出合同、截图和 HTML evidence，并新增 parser / URL 单元测试。
- `trend-radar`：新增 eRank Trend Buzz 数据源 `erank-trend-buzz`，采集 Etsy / Last 30 Days 关键词并写入现有趋势 JSON 合同，供 `fit-report` 自动合并；免费态可能只有预览，完整列表可通过 `ERANK_TREND_BUZZ_PROFILE` / `ERANK_TREND_BUZZ_CDP_PORT` 复用已登录账号权限。
- `trend-radar`：新增 `trend-fetch fit-report` 第二步，读取当天所有趋势源 JSON、四份基座文件和本地商品上下文缓存，输出按趋势词组织的 `fit-report.md/json`。报告只做人工判断（`可做 / 观察 / 不做`），不自动生成 Marketing Brief，不直连飞书 Base。
- `pinterest-autopin`：新增 `references/patches/pinterest-video-pin-support-a5ccaec.patch`，临时沉淀 Pinterest-autopin 视频 Pin 支持补丁，供拿到工具仓库权限后应用到发布工具源码。

### 修
- `shared/preamble.md` 与 listing / orders / supplier / business-knowledge / assets / content-asset-pool / social-publisher / pinterest-autopin 等 skill：把默认建库/查询口径从多个独立 Base 调整为店铺总 Base 内多张表；客户共享入口默认只给店铺总 Base，不默认共享知识库；机器人和 Hermes Agent 权限默认限定到当前店铺总 Base 与必要素材文件夹。
- `README.md` / `install.sh` / `scripts/etsy-stack`：安装、更新、工作区解析和文档从 Etsy 命名迁移到通用电商命名，同时兼容既有 Etsy 环境变量、缓存目录和工作区标记。
- `assets-library` / `image-synth` / `content-asset-pool`：把 Etsy / Pinterest 单平台约束调整为平台配置驱动，避免商品图、视频安全区、素材状态和发布目标只能服务单一平台。
- `listing-catalog` / `pinterest-autopin`：补充商品表 `分享链接` 字段，并要求商品型 Pinterest 发布使用该字段作为 `Link`，不再临时拼 Etsy listing URL；同步应用层架构图和表命名约定。
- `photo-style`：从 stack 中移除。Hermes 当前只能调用生图模型，不能把原图作为可控 reference/edit input 传给模型，生成结果和原图差异过大；因此移除 skill、CLI 安装入口、manifest 暴露和后续 TODO。
- `assets-library` / `image-synth` / `pinterest-autopin`：把 AI metadata / AI watermark 清理接到发布出口，而不是素材管理入口；Pinterest processed 图片从“清空所有 metadata”改为“只清 AI metadata + AI visible watermark，并保留标准 metadata”。
- `shared/preamble.md` / `shared/dependency-protocol.md` / `README.md` / `etsy-stack.json`：把供应商管理纳入 Foundation 层和安装 manifest。
- `shared/preamble.md` / `shared/dependency-protocol.md` / `README.md` / `etsy-stack.json`：把 `business-knowledge` 纳入 Foundation 层、店铺总 Base 表命名约定和安装 manifest；下游引用 Knowledge Cards 时默认 `SKIP`，不阻塞原流程。
- `listing-catalog`：模式 B 写 listing 时新增 step 5.6，可在礼物场景调研后按 `business-knowledge` canonical contract 检索 Knowledge Cards；无命中静默跳过，有命中先展示采用 / 拒绝 / 边界，再生成文案。
- `shared/preamble.md`：补充 Hermes cron 输出型报告的窄例外。用户在配置定时任务时确认固定输出目录后，cron 可追加新的时间戳报告 / JSON / raw evidence 文件；仍禁止覆盖旧报告或修改业务文件。
- `install.sh`：移除 trend-radar 的 retired 集合；新增 trend-radar npm 依赖安装 + Playwright chromium 安装 + `trend-fetch` CLI 链接。
- `README.md`：skill 表加 trend-radar 一行；仓库布局加 utility/input 层；运行环境加 node/npm；移除"趋势分析交给 CoWork"措辞。
- `install.sh` / `etsy-stack`：支持嵌套 skill 路径软链，并阻止 `pinterest-tool update` 默认拉旧 `easyaitech/Pinterest-autopin` 仓库；必须先核实真实工具来源或显式设置 `PINTEREST_AUTOPIN_REPO`。

## [0.4.0] - 2026-05-10

`stack 级`：把 6 个 skill 里重复的启动引导（版本检查 / 工作区解析 / 写入约束 / 工作语言）抽到 `shared/` 目录，加两层架构声明（Foundation / Application）和三级降级协议。每个 skill 净减 ~12-15 行重复 boilerplate，新增经营原则注入。

### 新增
- `shared/preamble.md`：stack 共享引导——版本检查 + 工作区路径解析（从 shop-foundation 搬出）+ 写入前通用约束 + 工作语言规则 + 经营原则引用
- `shared/dependency-protocol.md`：两层架构文档（基座层 4 个平级 + 应用层围绕基座运行）+ 三级降级协议（BLOCK / DEGRADE / SKIP）+ 各 skill 对基座文件的降级等级速查表
- `shared/ethos.md`：4 条经营原则（品牌一致性 > 效率 / 事实不可自编 / 授权才能发布 / 基座完整性优先）

### 重构
- 6 个 SKILL.md 启动检查段：从内联 10 行 boilerplate 改为引用 `shared/preamble.md`
- 6 个 SKILL.md 写入约束 / 工作语言段：从引用 `shop-foundation §...` 改为引用 `shared/preamble.md §...`，各 skill 只保留自身特有规则
- `shop-foundation/SKILL.md`：工作区路径解析（~40 行）搬到 shared/preamble.md；启动检查精简为引用 + 基座文件完整性检查（shop-foundation 特有）
- YAML frontmatter：基座层 4 个 skill 加 `layer: foundation`；应用层 2 个 skill 加 `layer: application` + `depends-on` 声明

### 修
- `install.sh`：skill 软链循环后加 `shared/` 目录的软链（同防御模式：非软链已存在则备份）
- `README.md`：仓库布局加 `shared/` 目录 + 两层架构标注

### 安装入口（钉死 v0.4.0）
```
curl -fsSL https://raw.githubusercontent.com/easyaitech/etsy-skills/v0.4.0/install.sh | bash
```

## [0.3.0] - 2026-05-08

`image-synth`：加全新 skill — 用 Hermes 自带生图能力把"图片需求 + 商品实拍图"合成成 1 张电商图或社媒图。卖家拍不起场景、拍不齐 lifestyle 槽是真痛点；上游 assets-library 模式 D 已经把"决定拍什么"压稳，下游需要一个出口让 AI 直接出图——专攻电商图（Etsy listing 槽位）+ 社媒图（Pinterest / Instagram / Story / 节日营销 banner）。架构按 stack 同构范式「输入 → 词库 → 文案」组装：输入 = brief + 实拍图 + BRAND.md；词库 = 5 类（mood / shot-spec / anchor / negative / format）；文案 = 英文 prompt + negative prompt。差异化 QA 闸门（电商图严格比对商品形态，社媒图仅检文字可读性 + 视觉禁区）+ 自动重试 ≤ 2 次 + 失败用户三选一。生成图先落 `<workspace>/.cache/image-synth/ai_raw/`，由用户选「入库（走 assets-library promote）/ 留 ai_raw / 丢弃」。

### 新增
- `image-synth/SKILL.md`：主入口；2 模式 + 3 反向触发条件；共享 11 步执行流 + 模式差异表
- `image-synth/references/prompt-vocabulary.md`：5 类词库映射规则 + 最终 prompt 拼装；用户口述 brief 时 ≤ 3 轮对齐流程
- `image-synth/references/qa-gates.md`：模式 A 5 项 / 模式 B 2 项 QA；批量 vision 调用约定（每 attempt 1 次 vision，避免 5x 放大）；自动重试 ≤ 2 次 + 第 3 轮失败用户三选一；QA 失败的图禁止入库
- `image-synth/references/output-layout.md`：`.cache/image-synth/ai_raw/` 落盘 + 同名 sidecar `.json` schema；入库走 `promoted/` / 丢弃走 `retired/`，各 7 天回滚窗口；promote 时透传字段表
- `image-synth/references/social-platform-specs.md`：Pinterest / Instagram (post / Story) / Twitter / Facebook 平台规范 + 自定义尺寸默认 shot-spec
- `image-synth/references/etsy-listing-image-specs.md`：Etsy 平台硬规则（文件大小 / 尺寸 / 格式 / 政策禁区）+ hero 主图特殊硬规则 + 与 hero QA 对接

### 修
- `assets-library/SKILL.md` 模式 D：加 step 11 反向触发 image-synth（用户选"不拍直接合成"），含 guard——若来自 listing-catalog 反向触发则跳过本步避免重复追问；与其他 skill 协作段加 image-synth；关键约束更新 `image-design` → `image-synth`
- `assets-library/PLAN-MODE.md`：frozen design doc 的命名同步（image-design → image-synth）
- `listing-catalog/SKILL.md` 模式 B step 10：从「shoot brief 二选一」改成「shoot brief / 直接 AI 合成 / 跳过」三选一；选 ② 时 invoke image-synth 现传 4 类礼物词库 + description 段 3 + 商品表该 SKU 行 in-memory
- `pinterest-autopin/SKILL.md` 模式 B：候选池空时拆出 step 3.5 三选一（assets-library promote / 反向触发 image-synth / 跳过），结构对齐 sibling 反向触发块；与其他 skill 协作段加 image-synth
- `etsy-stack.json`：skills 列表加 image-synth
- `README.md`：skill 表加 image-synth 一行；硬编码"X 个 skill"字眼改成"每个 / 所有 / stack 中"模板措辞，未来加 skill 不再 churn 计数；钉死 v0.3.0 安装入口

### 跨 skill 协议（vocabulary 收敛）
- 渠道值与 Etsy 槽位 ID 的取值集统一引用 [`assets-library/references/asset-index-base-schema.md` § 用途标签](assets-library/references/asset-index-base-schema.md) 与 [`etsy-listing-photo-slots.md § 3`](assets-library/references/etsy-listing-photo-slots.md)（contract source）；image-synth filename / sidecar / promote 透传 一律用 canonical 词汇，避免 promote 时词汇表分裂

### 安装入口（钉死 v0.3.0）
```
curl -fsSL https://raw.githubusercontent.com/easyaitech/etsy-skills/v0.3.0/install.sh | bash
```

## [0.2.0] - 2026-05-07

`assets-library`：加模式 D plan（拍前出 shoot brief）。现状是模式 A 建库 / B1 dump / B2 promote / C 查找 — 接到原料前的"决定拍什么"是空白。摄影没 brief 上手就拍 = 50 张里只有 5-10 张能用，关键 Etsy 槽位（hero / scale / packaging / size chart）经常忘拍要补拍。模式 D 在拍前给 SKU 出一份 markdown shoot brief，落 `1. 摄影/by-SKU/{SKU}/shoot-brief.md`，按 stack 同构范式「输入 → 词库 → 文案」组装：输入 = SKU 行 + BRAND.md + listing-catalog 礼物词库；词库 = Etsy 10 槽位社区 SOP（独立 reference）；文案 = 三段式 brief（A 槽位映射 / B Mood / C 镜头清单）。

### 新增
- `assets-library/PLAN-MODE.md`：模式 D 设计 doc（Approved，前置 office-hours 会话 2026-05-07，reviewer x2 = 6/10 → 8/10 PASS）
- `assets-library/references/etsy-listing-photo-slots.md`：Etsy 10 槽位社区 SOP；首段警示"平台只规定 10 张图，槽位无平台语义"；P0/P1/P2/P3 优先级定义；与 `Assets 素材池` 表 "用途标签"字段对齐的槽位 ID 词汇表（hero / variation / scale / size-chart / detail / lifestyle / packaging / brand-story / context / comparison）；PR1 仅做通用 SOP，按品类细化留 v2
- `assets-library/references/shoot-brief-template.md`：三段式 brief 模板骨架 + 填写指引（A/B/C/D/E + References 段；BRAND 缺失降级为 ⚠️ 占位；老 SKU 部分跑只填缺位行）

### 修
- `assets-library/SKILL.md`：description "三种触发 → 四种触发"加模式 D；"对外接口"段补商品表；"依赖关系"表补 BRAND.md 视觉禁区段、SHOP.md § 物料、商品表 SKU 行字段、listing-catalog 礼物词库；"三种执行模式 → 四种执行模式"；加模式 D 章节（10 步执行 + 部分跑分支 + 9a 逐层建目录 + 输入降级表 + 关键约束）；"与其他 skill 的协作"补 listing-catalog 礼物词库消费路径
- `assets-library/references/asset-index-base-schema.md`：用途标签字段词汇表加 Etsy 槽位 ID 段（与 etsy-listing-photo-slots.md 对齐）+ legacy 段（"Etsy listing 主图 → 等同 hero"等映射）；录入约定 §4 加"Etsy listing 用图建议 promote 时就勾槽位 ID（模式 D 部分跑反查依赖）"
- `assets-library/references/folder-structure.md`：`by-SKU/{SKU}/` 子目录列表加 `shoot-brief.md` 一行
- `listing-catalog/SKILL.md` 模式 B 加 step 10：listing 文案写入 Base 后追问"要不要顺手出 shoot brief"——用户同意时 invoke assets-library 模式 D，**调用方现传** 4 类礼物词库 + description 段 3 in-memory（避免走 Base 反推路径，词库新鲜可用）；用户跳过不阻塞
- `README.md` skill 表 assets-library 描述补"+ 拍前 shoot brief 生成（模式 D）"

### 安装入口（钉死 v0.2.0）
```
curl -fsSL https://raw.githubusercontent.com/easyaitech/etsy-skills/v0.2.0/install.sh | bash
```

## [0.1.7] - 2026-05-07

`stack 级`：加 Etsy 工作区路径解析契约。原本 5 个 skill 都用「项目根目录」隐式假设 cwd 就是工作区根——在 Hermes profile 隔离场景下 `$HOME` 是 profile sandbox HOME，靠 `~/` 推路径会让 BRAND.md 落到错误位置。新方案：`$ETSY_WORKSPACE` 环境变量 → `.etsy-workspace` 标记向上查找 → 都没有就停下问用户，绝不猜。

### 新增
- `etsy-stack workspace` 子命令：按解析顺序定位工作区根（环境变量 → 向上找标记），失败时给出明确错误信息并退出非零
- `etsy-stack init [DIR]`：在 DIR（默认 cwd）写 `.etsy-workspace` 标记文件；检测目标是 git 仓库时自动提示加 `.cache/` 到 `.gitignore`
- `shop-foundation/SKILL.md` §工作区路径解析：stack 级契约段，规定解析顺序、失败行为、不允许的写法（写死绝对路径 / `~/workspaces/etsy` 兜底 / 候选路径探测），下游 skill 引用

### 修
- `listing-catalog` / `orders-customers` / `assets-library` / `pinterest-autopin` SKILL.md：把「项目根目录的 BRAND.md / SHOP.md」统一改成「工作区根目录的 BRAND.md / SHOP.md」，并指向 shop-foundation 的契约段；引用表里的 `./BRAND.md` / `./SHOP.md` 改成 `<workspace>/BRAND.md` / `<workspace>/SHOP.md`
- `pinterest-autopin` runtime 路径迁移：`~/code/etsy-skills/tools/Pinterest-autopin/runtime/{pin_id}.json` → `<workspace>/.cache/pinterest-autopin/runtime/{pin_id}.json`。runtime 数据按工作区隔离（多店铺切换不互相污染、跟工作区一起迁移）；工具源码本体仍在 `~/code/etsy-skills/tools/`（开发者机器约定，与 stack 安装路径同性质）。`npm run pin:*` 改为传 runtime 文件的**绝对路径**，因工具 cwd 不在工作区
- `pinterest-autopin/references/runtime-setup.md` § 路径约定：runtime 改写到工作区，配 `<workspace>` 占位符 + 三层分离（工具源码 / 登录态 / runtime 数据）的理由
- `pinterest-autopin/references/publishing-flow.md`：流程图加 step 0（解析工作区），三阶段命令统一用 `<runtime>` 占位符替代旧的 `runtime/...` 相对路径
- `pinterest-autopin/references/pin-queue-base-schema.md`：runtime 路径示例同步
- `README.md` 加「工作区初始化（首次使用必读）」节，etsy-stack 命令清单补 `workspace` / `init`

### 安装入口（钉死 v0.1.7）
```
curl -fsSL https://raw.githubusercontent.com/easyaitech/etsy-skills/v0.1.7/install.sh | bash
```

## [0.1.6] - 2026-05-07

`listing-catalog`：把礼物 / 节日维度从「文末点缀」提升到「输入级模块」。现状 listing 写作过度聚焦物的维度（材质 / 工艺 / 形态），缺关系的维度（送给谁 / 什么节日）——而 Etsy 流量大头是礼物搜索意图，这块漏吃。新加 step 5.5 强制环节，按客单价档（< $20 / $20-$50 / ≥ $50）分流问法 + 词库结构，跟现有 BRAND/SHOP/eRank 的「输入 → 词库 → 文案」范式同构。

### 新增
- `listing-catalog/references/gift-scenario.md`：5-block 节点格式（与 erank-research.md 同构），礼物场景调研环节的执行细节。5 问（① 礼物倾向 ② 受众类型 ③ 场景 ④ 节日时机 ⑤ 受众画像）按客单价档分流；输出礼物词库 4 类 + 长尾语义短语；BRAND.md 三条硬过滤规则（避免说清单 / 禁忌形容词黑名单 / 同语域校验）+ 过滤决策可见
- `listing-catalog/references/holiday-calendar.md`：节日清单（西方默认 + 东方可选）+ 提前期规则（tag 90 天 / title 60 天 / description 强化 30 天）+ 通用送礼场景词库 + 节日命中查询格式。`last_updated` 字段 + 365 天陈旧检测

### 修
- `listing-catalog/SKILL.md` 模式 B：step 5（eRank 可选）后插入 step 5.5（礼物场景调研，**强制**）；step 1 必填项加「预期售价」「礼物倾向」；step 7 输出说明更新（13 tag 严格守恒、礼物槽数按档位 3/4/3、title 公式礼物维度从第 4 提到第 3、description 段 3 双小段）
- `listing-catalog/references/etsy-seo.md`：title 公式调整（礼物维度第 3 位）；tags 13 槽分三档分配表（位移规则——礼物槽多占的从「使用场景」槽位移而来，**不动品类 / 工艺槽**，13 槽硬守恒）；description 段 3 改名「使用 + 礼物场景」并给出双小段 verbatim 模板；季节性章节扩写——提前期规则表 + 跨节日 / 0 命中处理；SEO 自检清单加礼物维度项
- `listing-catalog/references/input-checklist.md`：必填项加「预期售价」「礼物倾向」；可选项里「使用场景 / 受众」拆分（自购为主 SKU 走「使用场景」、送礼 / 兼顾走 step 5.5 自动收集）；加「计划上架日」可选输入；不要向用户索要的清单加「礼物词库」

### 安装入口（钉死 v0.1.6）
```
curl -fsSL https://raw.githubusercontent.com/easyaitech/etsy-skills/v0.1.6/install.sh | bash
```

## [0.1.5] - 2026-05-06

`listing-catalog`：加 eRank 调研可选环节（5 节点）。`scripts/check-update.sh`：原本只比 tag，tag 没动就报"已是最新"——两次发版之间合到 main 的 commit（典型场景：刚 merge 的 feature 还没打 tag）用户那边永远看不到提示。这次加 main 推进检测。

### 新增
- `listing-catalog/SKILL.md` 模式 B 第 5 步：按 SKU 价值 + 用户 eRank 账号情况 gate 一个可选预调研，5 节点（选品验证 / 关键词词库 / 标题模式 / tag 反查 / 定价对标）驱动 title + 13 tag + 定价文案
- `listing-catalog/references/erank-research.md`：5 节点的执行细节、网页跑 + 贴回数据的协作模式、字段约定
- `listing-catalog/references/etsy-seo.md` / `input-checklist.md`：被动钩子提示 erank-research.md 存在，不进 hot path

### 修
- `scripts/check-update.sh` 加 main 推进检测：在 tag bump 路径之外加第二条——用户跟 main 走 + `origin/main` 比 HEAD 领先 → "main 比当前快 N 个 commit"。tag bump 仍优先；detached HEAD（用户显式钉了 tag）和别的分支（dev 自己的工作分支）都不打扰
- `scripts/check-update.sh`：`stat -c %Y`（GNU）放前面、`stat -f %m`（BSD/Mac）走 fallback。Linux 上 `stat -f %m FILE` 会被解析成"按文件系统 stat 文件 %m 和 FILE"——stdout 多行 `File:` / `ID:` / `Block size:` 污染 `last_ts`，配合 `set -u` 让缓存命中分支崩在算术比较那一步。后果：5 个 skill 串行激活时第 1 个走网络路径正常 emit，后 4 个命中缓存全部静默 abort

### 重构
- `scripts/check-update.sh` 缓存拆 `latest-tag` / `latest-main` 两份；`install.sh` 和 `etsy-stack check` 清缓存改 `latest-*` glob，顺手扫掉历史 `latest-version`
- `scripts/check-update.sh` 路径 2 把 `latest_main` 空检查前置（fail fast），fetch 失败的退化场景下少 spawn 一次 `git symbolic-ref`

### 安装入口（钉死 v0.1.5）
```
curl -fsSL https://raw.githubusercontent.com/easyaitech/etsy-skills/v0.1.5/install.sh | bash
```

## [0.1.4] - 2026-05-05

`assets-library`：拆 dump → promote 双段流程，原片冷藏不进 Base、promoted 成品才进 Base。下游 `pinterest-autopin` / `listing-catalog` 跟着适配。背景与决策见 [`assets-library/REDESIGN.md`](assets-library/REDESIGN.md)。

### 重构
- `assets-library/SKILL.md`：模式 B 拆成 B1（dump 批量入冷藏，**不**录 Base）和 B2（promote 单条上货架，编辑成品 + 录 Base + BRAND 合规自检）；模式 B1 加 3 路决策树（整批 shoot / 已知 SKU / UGC）；模式 C 拆"找成品走 Base / 找原片走文件夹"；frontmatter description 重写
- `assets-library/references/asset-index-base-schema.md`：设计原则 4「录入即合规」→「**Promote 即合规**」；推荐视图（"待整理"→"待派渠道（用途未填）"）和录入约定段对齐 B2 promote
- `assets-library/references/folder-structure.md`：加"冷藏 vs 货架"小节 + 目录树注释 raw / edited 进 Base 状态；shoot-archive 改为 B1 dump 默认目的地
- `assets-library/references/naming-convention.md`：加"两阶段命名"段——dump 接受相机原始名，promote 强制按公式；改名时机段拆三档
- `assets-library/references/asset-types.md`：视觉合规自检章节改名"（B2 promote 时）"；RAW 段明确不进 Base；客户拍摄 row 加 B1/B2 流程注释
- `pinterest-autopin/SKILL.md`：模式 B 第 3 步加 4 路 fallback（在 Base ✅ / 缺 Pinterest 用途 / 未授权 / 不在 Base 反向触发 B2 promote）；硬性约束"未授权 UGC 一律拒绝"软化为指引走授权 / promote 流程
- `listing-catalog/references/base-schema.md`：加"反查素材：商品表 ↔ `Assets 素材池` 表"段——反向关联看到的是 promoted 成品，原片不在反查结果里要直接打开 raw/ 目录

### 新增
- `assets-library/REDESIGN.md`：office-hours 会话产物，记录这次 refactor 的决策、三种节奏（a 集中 shoot 主 / b 零散补拍辅 / c UGC 槽位）与落地步骤

### 安装入口（钉死 v0.1.4）
```
curl -fsSL https://raw.githubusercontent.com/easyaitech/etsy-skills/v0.1.4/install.sh | bash
```

## [0.1.3] - 2026-05-05

`listing-catalog`：把"每条 listing 必须有视频"和"图/视频 alt"补进 schema 与流程。

### 新增
- `listing-catalog/references/base-schema.md`：核心字段加 `视频链接`（标注店铺硬性约束：每条 listing 必须有视频，否则状态停草稿）；辅助字段加 `图片 Alt (EN)` / `视频 Alt (EN)`
- `listing-catalog/references/input-checklist.md`：必填项加"产品视频（1 条，5–15 秒）"，没视频不进上线流程
- `listing-catalog/references/etsy-seo.md`：加 Image / Video Alt Text 段（长度、写法、差异化原则、例子、Base 字段对齐）；SEO 自检清单增 2 项（视频就位 + alt 已写）

### 安装入口（钉死 v0.1.3）
```
curl -fsSL https://raw.githubusercontent.com/easyaitech/etsy-skills/v0.1.3/install.sh | bash
```

## [0.1.2] - 2026-05-05

`/simplify` 收掉冗余状态 + 热路径精简。

### 重构
- 删 `.installed-version` 文件：current 直接从 `git describe --tags --always` 推导，少一份会和 git 飘的状态
- `check-update.sh` 热路径重排：缓存命中且无更新时只跑 stat / date / cat，git 调用推迟到 emit 内部 lazy 求值；首装当日（无 latest 缓存）少 2-3 个 spawn
- `check-update.sh`：`awk -F/` → `sed`，少一个进程
- `install.sh`：去章节装饰注释，保留 WHY 注释；symlink 分支只对"非软链的真实文件 / 目录"备份

### 修
- `check-update.sh` emit_if_behind：加 semver guard，避免 main 用户（current = `v0.1.1-N-gabc`）看到误报"反向降级"提示
- `install.sh`：`merge --ff-only` 失败不再静默吞，warn 提示用户人工介入

### 优化
- `README`：去掉每发版必过期的 SHA256 行（HTTPS 已经是真正的保护）

### 安装入口（钉死 v0.1.2）
```
curl -fsSL https://raw.githubusercontent.com/easyaitech/etsy-skills/v0.1.2/install.sh | bash
```

## [0.1.1] - 2026-05-05

代码审查后的稳健性补丁。

### 修
- `install.sh`：当 `ETSY_SKILLS_REF` 指 tag 升级时不再撞 detached HEAD（之前会报 "no tracking information"）
- `check-update.sh` / `etsy-stack`：`.installed-version` 为空文件时不再产生 ` → vX.Y.Z` 这种掉了"current"段的假提示
- `shop-foundation` 启动检查段落和其他 4 个 skill 对齐文案

### 优化
- `install.sh` / `etsy-stack`：Python 路径走环境变量传值，不再把 bash 变量当字符串字面量插进 Python 源码
- `etsy-stack.json`：删掉没人读的 `version` 字段（版本来源是 git tag）
- `etsy-stack list`：清死代码（unused `import sys` / `target = readlink`）

### 安装入口（钉死 v0.1.1）
```
curl -fsSL https://raw.githubusercontent.com/easyaitech/etsy-skills/v0.1.1/install.sh | bash
```
SHA256：`cbbb1b34a93c1903b9e2a2c2a4378c0ac825d2c13ef1ff6c39a88ec4c5a8132b`

## [0.1.0] - 2026-05-05

首发版本。

### Skills
- `shop-foundation` — BRAND.md / SHOP.md 元基础
- `listing-catalog` — 商品目录表 + Etsy listing 文案
- `orders-customers` — 订单 / 客户表 + 客服 SOP
- `assets-library` — 飞书云空间素材库 + `Assets 素材池` 表
- `pinterest-autopin` — `Pinterest Queue` 表 + 外部 Pinterest 自动发布工具

### Bundle 工具链
- `install.sh` — clone + 软链 + 安装 CLI（默认 HTTPS clone，匿名可装 public 仓库）
- `etsy-stack.json` — manifest，列出 bundle 包含哪些 skill
- `etsy-stack` CLI：`version` / `check` / `update` / `list` / `where`
- `scripts/check-update.sh` — 24h 缓存的远端 tag 比对，**5 个 skill 启动时**都会静默调用

### 安装入口（陌生人）
```
curl -fsSL https://raw.githubusercontent.com/easyaitech/etsy-skills/v0.1.0/install.sh | bash
```
钉死 tag 版本是推荐做法——`main` 上的 install.sh 后续会变。
