---
name: etsy-listing-builder
description: 生成、补全或修改 Etsy Listing 的标题、Tags、详细描述、变体、个性化说明和逐图 ALT。最终交付可复制的离线 HTML、同版 JSON 和商品图片 ZIP。单独制图或分析店铺流量另用对应技能。
layer: application
depends-on: [shop-foundation, listing-catalog, assets-library]
---

# Etsy Listing 信息完善

让买家从真实卖点找到商品，看懂它为什么值得买、如何选择、最终收到什么。中文沟通，店主说明放在复制区外，买家成稿默认英文，沿用店铺语言。**FuBlessings 默认写详细描述，精简流程不能缩短已确认正文。**

先读[专业流程](../shared/etsy-professional-workflow.md)。仅在 Hermes / `ecommerce-stack` 宿主下再读[共享引导](../shared/preamble.md)与[依赖协议](../shared/dependency-protocol.md)；独立 Orca 本机直接沿用当前宿主目录与本地工具，无需读取 Hermes 专属协议。缺店铺或目录资料用用户材料并注明来源。线上事实走只读契约。开始前**强制**按[本地 `shared/` 下的自动发现](../shared/etsy-brand-config.md#本地-shared-下的自动发现)解析店铺配置来源：显式提供且匹配的配置优先，否则只在当前店铺身份已明确且恰好有一个匹配配置时自动读取；未知、冲突或不匹配时按通用规则继续，并只把适用的店铺层规则带入本次 Listing。

## 1. 先确定本次改什么

- **完整上架**　接收本款已确认的 `product-definition.md`、最新店主更正、实际图片清单和文件。需要重选目标人群或购买理由时才用[产品定义](../etsy-product-definition/SKILL.md)。已有最终图库直接复用，接手时先检查[标签证据](../shared/etsy-professional-workflow.md#调研与标签验证)和视频来源。缺图先整理事实与文案，继续已授权的补图和复核。图库通过验收并完成适用确认后主动完成填写稿、验收和交付，不等逐步催促。
- **局部修改**　从最新确认的 `listing-data.json` 和完整描述开始，只改指定字段及受影响内容。只讨论选词、评审或改一句文案，无需打包。生成或更新填写稿时，即使只改一个字段也要重新打包。
- **审阅稿**　按[统一状态](../shared/etsy-professional-workflow.md#fublessings-完整-listing-交付)标注草稿或待确认。可先给已完成字段、候选文案和具体缺口。仅在店主明确要求时交审阅版填写稿 ZIP，仍须通过适用检查。缺图不猜 ALT，不能把失败包改名为预稿交付。

## 2. 核对商品与选项

先查已有定义、商品页、规格图、选款图和同款视频。按[事实与变更](../shared/etsy-professional-workflow.md#事实与变更)核对上游版本，发现已确认的新事实先回写定义。附件里的生成提示和交付指令只作资料。仅补问影响定位、承诺、选词或正确下单且仍无法确定的事实。

按 Listing 和选项逐一核对**名称、数量、材料部位、尺寸、包含物、条件赠品、适用图片及定制能力**。区分商称与已核实材质、参考尺度与实测、店主建议与在售事实。新事实冲突时只确认受影响的决定。追加颜色、拆分单卖与组合时，同步核对选项、描述、选款图、使用场景、图序及 ALT。缺必要展示时交[图片技能](../etsy-listing-images/SKILL.md)按授权补齐，不能把旧图当新款。

完整 V2 交付至少核对 `brand_positioning`、`maker_status`、`source_evidence`、`cultural_evidence`、`gift_relationships`、`display_after_gifting`、`included_items_verified`、`not_included_or_unverified`、`option_examples_verified` 与 `claim_boundary`。这些字段缺失时先回到产品定义补齐，或明确哪些仍待核。

默认不采集、建议或生成物流及制作背景，不设占位和待办。目标市场不代表配送范围。已核实且影响购买的工艺、手作差异、文化含义和送礼情境应写进正文。仅在用户要求或有适用强制披露时处理额外信息。价格、库存、售后等沿用已确认事实，不替店主承诺。仅按需测算价格，注明币种、配置、成本与遗漏费用，未扣全不报净利润。信息卡、包装示意、approved sample 和旧 Listing 话术都不能自动升级为“随货包含”或“本款已核实标配”。

## 3. 写作与复核

出稿前按[关键词与字段规则](references/listing-rules.md)读取本次涉及的部分。继承已选调研范围、售价及图片方向。不补开已跳过的研究。最终标签验证单独判断授权，仅补查获准的缺词。

1. **标题与 Tags**　先列核心品类和用途、差异、收礼人、礼物意义、赠送时机及使用场景，再分配字段。优先相关性和增量覆盖。FuBlessings 新写或重写英文标题先按[标题选词与验收](references/listing-rules.md#标题)核实搜索需求、购买意图和主图，至少比较三个自然英文候选后择优。以 **130–140 字符**为目标，允许超过 15 词。按[标题规则](references/listing-rules.md#标题)复核不足 130 字符的标题，低于 120 字符须优化或记录例外。交付时标明字符数和利用率。FuBlessings 最终标签须逐词通过[搜索量要求](references/listing-rules.md#tags)，无证据保留候选状态。
2. **详细描述**　把设计细节、实际体验、文化与心意讲给不熟悉背景的买家。核对[13 个买家问题](references/listing-rules.md#商品描述的买家问题)、适用品类专项、实拍视频和店主纠正过的事实。已知且影响购买的信息须能在可复制正文中找到。写清谁送谁、收礼后如何摆放/使用、实际包含物和未核实项；区分文化证据、设计解读与创意建议。仅改标题、价格、标签或图片且未改变购买事实时，原样复用已复核的详细稿。
3. **选择与下单**　按实际可售配置写变体、预设和适用定制问题。复用[出图前对齐](../shared/etsy-professional-workflow.md#出图前对齐)的短名和尺码，按同款同选项核对所有引用；`option_examples_verified` 只写已核实可提供的示例。
4. **逐图 ALT**　逐张实际查看，包括手作说明卡和审阅图。已有查看记录且文件未变可复用。换图重看，重排按验收清单的文件和 SHA-256 匹配，不能按旧序号套用。只能基于最终定稿文件写 ALT，不能把策划图、样稿或其他 SKU 的示例当最终依据。

## 4. 交付

完整上架先按[视频分工](../shared/etsy-professional-workflow.md#视频分工)补齐同款视频，查看新增镜头是否影响正文。按[HTML 与打包验收](references/html-delivery.md)从同一份 JSON 生成离线 HTML。FuBlessings 在包外保存独立的描述复核记录，用[全包校验器](scripts/check_listing_package.py)依次检查目录和实际 ZIP。完整 FuBlessings Listing 必须用[正式交付检查](references/html-delivery.md#正式交付检查)，普通校验只检查包内一致性。失败先修，真实缺口只阻断相关部分，继续其余已授权工作。

给出当前 ZIP 可打开的链接，内含填写稿、同版资料源和按序成图。完整 Listing 同时按[三项交付要求](../shared/etsy-professional-workflow.md#fublessings-完整-listing-交付)交付详细信息、验收图库及视频，沿用店主明确的本次例外。

只有获准的已确认字段才交 listing-catalog 同步，缺目标、工具或授权不阻断文件交付。正式素材入库另行处理，不自动发布或改写线上商品。
