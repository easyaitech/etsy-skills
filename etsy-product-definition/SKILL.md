---
name: etsy-product-definition
description: 为已有商品确定 Etsy 定位、目标买家、购买理由、款式与表达方向，按需研究关键词、竞品或价格。交付完整 HTML 产品定义和同版 Markdown，供商品图片与上架文案使用。
layer: application
depends-on: [shop-foundation, listing-catalog, assets-library]
---

# Etsy 产品定义

让店主能决定**卖哪一款、主要卖给谁、为什么选它、拿什么证明**。中文讨论，面向买家的示例用目标市场语言，默认英文。已有明确方案只需[修图](../etsy-listing-images/SKILL.md)或[改文案](../etsy-listing-builder/SKILL.md)时直接进入相应技能。

先读[专业流程](../shared/etsy-professional-workflow.md)。仅在 Hermes / `ecommerce-stack` 宿主下再读[共享引导](../shared/preamble.md)与[依赖协议](../shared/dependency-protocol.md)；独立 Orca 本机直接沿用当前宿主目录与本地工具，无需读取 Hermes 专属协议。缺店铺、目录或素材池时用已有资料并注明来源，线上 Listing 仍走只读契约。开始前**强制**按[本地 `shared/` 下的自动发现](../shared/etsy-brand-config.md#本地-shared-下的自动发现)解析店铺配置来源：显式提供且匹配的配置优先，否则只在当前店铺身份已明确且恰好有一个匹配配置时自动读取；未知、冲突或不匹配时按通用规则继续，不自造店铺层约束。

## 1. 先查资料，只问影响决定的缺口

- 复用本款最新定义、确认和纠正记录。收到商品链接，先看详情正文、规格选项、轮播、尺寸图及可用视频。短链或静态页不全时，尝试已授权的本地浏览器和已保存素材。仍看不到才说明具体缺哪项，别向店主重索整页照片。记录[视频来源与权限](../shared/etsy-professional-workflow.md#视频分工)，读取素材与公开使用分别判断。
- **按实际售卖配置整理事实。** 逐款区分单卖、组合、数量、条件赠品、材料对应部位、尺寸与测量边界、用途、工艺、可定制内容及素材依据。供应商展示范围不等于本店在售范围。照片只能佐证可见细节，手掌参照不能当实测，材料商称不能证明天然属性或产地。同步整理 `maker_status`、`source_evidence`、`included_items_verified`、`not_included_or_unverified`、`option_examples_verified` 与 `claim_boundary`，把商品事实、文化证据和创意建议分开。
- 按[事实与变更](../shared/etsy-professional-workflow.md#事实与变更)应用本款最新更正。资料冲突或未知项会改变商品身份、目标市场、主攻方向或核心承诺时，集中问清受影响项。其他缺口列明并继续。市场不能从语言、题材或词库所在地推断。无需提前采集整套物流或制作背景。

## 2. 调研只做选定范围

新定义未说明时先问一次「这次直接做产品定义、只查大类和本品关键词，还是另有调研问题？」等待期间可整理事实，不自行启动研究。已选范围直接沿用，可随时缩小或取消。完整上架同时按[调研与标签验证](../shared/etsy-professional-workflow.md#调研与标签验证)核对已有证据，提前说明缺口。单独定义无需凑齐 13 个 Tags。

| 已知选择 | 下一步 |
| --- | --- |
| 不调研、直接做 | 跳到定位。搜索表达按事实拟定，缺热度依据的标未验证。无需任务书或验收报告。 |
| 只查关键词 | 先找上位品类高搜索词，再核对本款能满足的搜索意图。交大类榜和本品机会表。保留相关大词，即使竞争高。仅做必要的结果页核对，不扩展到竞品定价、买家动机或全面定位研究。 |
| 其他专项或完整研究 | 专项只答约定问题。完整定位结合需求数据、实际竞品与替代品、买家反馈和本店履约能力。 |
| 已有研究包 | 直接验收对应范围，不补写任务书。已有可用证据只补缺口。 |

需新研究时按[调研任务书](references/research-brief.md)明确问题、市场、排除项与回传证据，交付 `research-brief.html` 和同版 Markdown。店主安排他人研究时等待回传，已授权自行查询时直接执行，不自行派工。

收到结果按[调研与判断](references/research.md)交付 `research-assessment.html` 和同版 Markdown。逐题标证据编号、可回答／弱信号／无法回答及反例。数据不足说明最小补充办法，店主可带着未知继续。范围外不算缺项，店主选择不等于市场验证。

## 3. 给出一个能执行的推荐

1. **购买理由**　从买家的具体场景出发，说明谁买、谁用、触发点、替代选择、本款的优势与代价。用实物差异解释实际收益，区分商品事实、店主决定、策略建议与市场证据。确有取舍再比较少量方案，不编销量、排名或评分。
2. **范围**　写清主攻、辅助和排除的用途及原因。只有搜索意图、实际配置或所需展示明显不同才建议拆 Listing。拆分后分别保留名称、选项、包含物、关键词及证据，不能把被排除的用途带回下游。新包装、定制服务、套装等提议单列，落实前不承诺。
3. **表达**　给买家熟悉的品类名和少量示范语。每条主张写明买家收益、真实依据、文案怎么说、图片要证明什么和缺什么素材。交代完整外观、佩戴或用法、场景与尺度，图序和设计留给图片技能。
4. **FuBlessings 手作商品**　说明手作或天然材料带来的真实差异、可见细节对应的文化含义、送给谁及何时送、借它表达什么。标明自用与礼赠的主次。向不了解中文的买家简释人名、字义或意象与本款的关系。区分有出处的传统、当代设计解读和建议的祝愿，不编典故或功效。按[出图前对齐](../shared/etsy-professional-workflow.md#出图前对齐)记录待核项与明确例外。
5. **V2 交接字段**　产出 `brand_positioning`、`maker_status`、`source_evidence`、`cultural_evidence`、`gift_relationships`、`display_after_gifting`、`included_items_verified`、`not_included_or_unverified`、`option_examples_verified` 与 `claim_boundary`。可借鉴的示例或店铺范例单列，并标注适用 SKU 边界；不能把某个婚礼卷轴、包装示意或旧 Listing 话术自动外推到别的款式。
6. **价格**　沿用已定售价、币种、配置和确认状态，未定不阻断其他工作。需要分析才读[定价参考](references/pricing.md)，按已有资料给条件化建议。仅在选择定价调研时新增竞品采样。

## 4. 确认与继续

按[交接清单](references/handoff.md)和[HTML 报告要求](references/html-report.md)交付完整 `product-definition.html` 与同版 `product-definition.md`。明确当前是待确认还是已确认、剩下哪项会影响什么。仅新定位或实质变化需要确认，改措辞不重开方向讨论。已明确确认时同步更新 HTML 与 Markdown 的状态，不把已完成的决定留为待确认。

交接前按[共享清单](../shared/etsy-professional-workflow.md#出图前对齐)定好选项短名、尺码与定制范围。单独定义到此结束。完整上架在确认后将同版定义、原始素材和未决项交给[图片技能](../etsy-listing-images/SKILL.md)，按共享流程主动继续，不自动发布。
