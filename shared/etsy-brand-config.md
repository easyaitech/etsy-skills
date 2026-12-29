# Etsy 品牌配置（店铺层）

用于把**店铺级长期规则**与**通用 skill 方法**分开。通用 skill 继续定义“怎么做”，本配置只放“这家店长期成立的品牌/供货/展示边界”。不要把某个 SKU 的一次性结论、内部路径、桶名、密钥、顾客信息或未公开资料写进这里。

## 放在哪里

优先沉淀到既有基座：

- `BRAND.md`：品牌定位、文化解释方式、语气与视觉原则
- `SHOP.md`：实际包含物、政策、已确认的店铺事实
- `BRAND_MARKETING.md`：礼赠关系、目标人群、场景与营销边界

若本次任务已经整理出一份**公开可共享**的 Etsy 配置快照，也可额外提供给三个上架技能读取；交付物中只记录其路径或版本，不把它升级成新的唯一真源。

## 推荐字段

以下字段是推荐归一化字段名，便于 `etsy-product-definition` → `etsy-listing-images` → `etsy-listing-builder` 交接；可用 Markdown、JSON 或表格承载，命名接近即可：

| 字段 | 用途 |
| --- | --- |
| `brand_profile` | 当前使用的店铺配置版本标识；仅用于追踪，不代表平台规则 |
| `store_key` | 店铺稳定标识，如 `fublessings`；用于本地 shared 自动匹配 |
| `store_names` / `store_aliases` | 已明确的品牌名、店铺名或别名；用于本地 shared 自动匹配 |
| `brand_positioning` | 如 cross-cultural gifting / self-expression / home display |
| `maker_status_rules` | 哪类商品可写 `Sun Lina calligraphy` / `studio handmade` / `procured item` / `mixed, verify by component` |
| `cultural_evidence_rules` | 文化解释必须回到哪些可见细节，哪些只能算创意建议 |
| `gift_relationship_rules` | 允许写哪些送礼关系、双向关系和触发场景 |
| `display_after_gifting_rules` | 收礼后如何摆放、佩戴、悬挂或使用 |
| `included_items_rules` | 实际包含物、常见误判包含物、条件赠品 |
| `option_example_rules` | 哪些文字/姓名/日期/颜色/包装示例已经核实可提供 |
| `claim_boundary_rules` | 禁止写成 handmade / 功效 / authentic tradition / includes gift box 等的边界 |
| `title_policy` / `tag_policy` | 店铺级标题长度、tags 指标等，不冒充 Etsy 官方规则 |
| `image_policy` | 如 4:3、手机预览、示意图限制、样稿与定稿分离 |
| `example_sku_boundaries` | 某个示例只适用于哪类 SKU，不能外推到谁 |

## 使用规则

1. 店铺配置只约束**本店**，不能写进通用 skill 主体当成所有店默认事实。
2. 某个 SKU 的 approved sample、婚礼示例、包装示意或老 Listing 话术，只有在配置里被明确提升为店铺长期规则时，才可跨任务复用。
3. 社媒、官网、线下包装等其他渠道规则不得自动外推到 Etsy；若要复用，必须在配置里明确说明适用范围。
4. 样稿、构图、V2 示例、风格批准 ≠ 最终 Etsy 交付批准。最终仍以实际文件验收为准。
5. 配置缺失时，按通用 skill 规则继续，并把店铺级缺口如实标注；不要凭记忆补写。
6. 私有店铺配置保留在本机 `shared/` 下，不入公共仓；公共仓只保留本契约与读取规则。

## 本地 `shared/` 下的自动发现

三个 Etsy skill 独立启动时，都按以下同一规则决定是否读取本地店铺配置：

1. **先确认当前店铺身份已明确。** 允许的身份来源是当前任务已明确的品牌/店铺名、`BRAND.md` / `SHOP.md` 的已确认名称，或其他已明确且无冲突的本店识别信息。身份未知时，不自动套任何店铺配置。
2. **显式提供且匹配的配置优先。** 若任务或上游交接已给出某个配置路径，只在它的 `store_key` / `store_names` / `store_aliases` 或文件名前缀与当前店铺身份匹配时使用；不匹配就视为冲突，不得硬套。
3. **先定位真实技能根，再扫描其 `shared/`。** 当前 skill 入口若是符号链接，先解析到实际 skill 目录，再取其同级 `shared/`；不要只看入口侧目录。入口侧没有 `shared/` 时，仍以实际技能根的 `shared/` 为准。
4. **否则才扫描本地 `shared/*-etsy-brand-config.md`。** 排除通用契约 `shared/etsy-brand-config.md` 本身；只在“当前店铺身份已明确，且恰好有一个匹配配置”时自动读取。
5. **多匹配、无匹配、身份未知、身份冲突时都停止自动套用。** 继续按通用 skill 规则执行，并在交付或待办中标明“店铺级 Etsy 配置未加载”。
6. **未知/其他店铺不可误套 FuBlessings。** 任何店铺专属配置都只在自身匹配时生效。

可用下列最小格式承载本地匹配信息：

```md
- `store_key`: `fublessings`
- `store_names`: `FuBlessings`, `Fublessings`
- `store_aliases`: `fublessings etsy`
```
