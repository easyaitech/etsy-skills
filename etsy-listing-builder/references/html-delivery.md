# HTML 交付与一致性检查

以当前 `listing-data.json` 生成同版 `listing.html` 和 ZIP。修改前保留可恢复版本及用户另改内容。记录商品、店铺、定义路径与版本、市场、语言、币种、事实来源、最新纠正、关键词依据、字段与变体映射、图片和真实待办。若本次启用店铺层 Etsy 配置，额外记录 `brand_profile` 及 `handoff_v2`。分开记录文案、图片确认、平台适用和清理状态。确认后清掉失效待办，只标一个当前版本。

## 页面与复制

离线 HTML 内嵌样式和交互，不依赖服务器或外部字体。正文及属性转义，外部资料不作可执行内容。按实际后台排列页面和侧栏，默认图片与视频 → 分类 → 标题 → 描述 → 变体 → 材料 → Tags → 尺寸。仅显示适用项，个性化按问题类型展开，价格等经营项按需加入。研究依据放末尾，可折叠。

每个复制值用唯一的纯文本 `pre` 或 `textarea`，配一个 `button`，其 `data-copy` 等于目标 id。复制全文，不含字段名、中文提示、统计或待填占位。实际成功才提示成功，失败可手选。已确认、建议和缺失状态放在复制区外。

## 全字段与逐图验收

下表为 FuBlessings [全包校验器](../scripts/check_listing_package.py)的输入。旧模板兼容原调用，最终复制值与 JSON 逐字一致。除图片外，索引从 0 起。

| JSON 字段 | 复制 id 与要求 |
| --- | --- |
| `title`、`category_hint`、`description` | `title-copy`、`category-copy`、`description-copy`。分类按实际选项核实。 |
| `tags` | 字符串列表，用半角逗号加空格连接。仅一个 `tags-copy`，显示实际项数。 |
| `materials` | 字符串列表，逐项 `material-0` 等。 |
| `variations` | 对象列表，`name` 对应 `variant-0`，`options` 字符串列表对应 `option-0-0` 等。若有 `color_options`，与一个变体的选项及顺序一致。 |
| `dimensions`、`personalization` | 各为含 `label` 和 `value` 的对象列表。按测量对象和单位、问题标题、适用说明或选项逐项列出，复制 `value`，id 为 `dimensions-0`、`personalization-0` 等。尺寸数值可单独复制。 |
| `images` | 按图序每项含 `file`（如 `images/01-ring.jpg`）、实际文件 `sha256` 和英文 `alt`。对应 `img` 的 src、alt 和顺序须相同。显示缩略图、文件名、可见 ALT、字符数与 `alt-01` 起的复制字段。 |
| `brand_profile`、`handoff_v2` | 不放入复制区；用于记录本次采用的店铺配置版本，以及 `brand_positioning` / `maker_status` / `included_items_verified` / `claim_boundary` 等 V2 交接字段。 |

材料、变体、尺寸、个性化四组确不适用时用空列表，在 `field_notes` 同名键写依据。未知不能当不适用。换图同步引用、摘要和 ALT，排除旧版与未选图。审阅包内每张图也适用。

## 描述复核与防回退

FuBlessings 每款每版在包外保留 `description-review.json`。先独立通读买家能复制的英文全文，再对照本款实物、店主纠正、视频和[详细描述要求](listing-rules.md#fublessings-已确认的详细描述偏好)。旧稿无记录时从最近完整稿补审，别用临时摘要替换正文。

- `questions` 对象使用[13 个买家问题](listing-rules.md#商品描述的买家问题)的全部英文键。值用正文原句或连续引文，确不适用或缺依据时写「不适用：具体理由」或「待核：具体缺口」。已核实且影响选购的遗漏先补正文。
- `details` 为非空对象，把关键事实、店主纠正和适用专项逐条对应到正文原文。[首饰专项](listing-rules.md#首饰描述中的买家问题)中待核或不适用的理由另记 `category_notes`。
- `sha256` 在内容复核后对完整 `description` 字符串按 UTF-8 原换行计算十六进制摘要。禁止打包时自动重建记录或失败后直接刷新摘要。

正文未变沿用原记录。正文改变先比对新旧全文，核对删除原因及授权，重审后另存记录。明确要求的短版独立保存，常规改稿仍以详细版为准。

## 打包与实测

1. 核对[字段规则](listing-rules.md)及实际复制值，计入空格、标点与换行。核实名称、编号、含义、尺寸换算、包含物、价格与图片一致。对最终 Tags 另列原词、来源、观察日期、指标、超过 500 的数量及低于 50 或未核实的词。另查数据原件、口径和有效期，人工判断事实、引文和 ALT。
2. 从技能目录运行第一条。普通审阅或局部交付用下列命令，FuBlessings 正式成品用下节带参数的两条命令。通过后将 `listing.html`、`listing-data.json` 和实际引用的 `images/` 放在 ZIP 根层，视频如需随包只放已登记的同版成片，再运行第二条。使用实际路径，复核记录在包外。每次改稿均重建 ZIP。任一步失败修复源稿或模板后重验。

```sh
python3 scripts/check_listing_package.py "$package_dir" "$review_file"
python3 scripts/check_listing_package.py "$zip_file" "$review_file"
```

3. 解压实际交付包，离线打开 HTML。核对图数、顺序、文件名、相对路径、链接和桌面／窄屏布局。实际点击复制并对比全文，尤其长描述、Tags 和每张 ALT。不能验证的项目如实说明，缺必需内容不交失败包。
4. 正式包只引用通过验收的同版成图。完整交付另核适用的清理记录、公开链接和视频。只交已授权的审阅版时标清未决项和可用范围。脚本已调用[描述校验](../scripts/check_listing_description.py)，不必再单独跑一次。

## 正式交付检查

FuBlessings 在标题复制区外显示字符数和利用率（如 133/140，95%）。按[标题规则](listing-rules.md#标题)复核。正式包标题不足 120 字符时，JSON 须提供非空的 `title_exception_reason`，仅供店主复核，不复制到标题。

仅用于 FuBlessings 完整上架。沿用现有 `listing-data.json`，按[共享状态](../../shared/etsy-professional-workflow.md#fublessings-完整-listing-交付)写 `delivery_status`。草稿、待确认或旧包只能做普通检查。不得靠改状态、重算摘要或补空记录放行。

| 现有资料中记录什么 | 正式检查所需的值 |
| --- | --- |
| 定义与待办 | 记录定义路径和版本。`definition_sha256` 取本轮实际采用、已确认的 Markdown 文件字节摘要。验收时另取当前最新定义比对。仅有已确认事实稿的独立接入可沿用该文件。影响本次交付的 `pending` 须为空列表，非阻断备注单列。 |
| 验收 | `status` 对象的 `definition`、`visual`、`platform`、`copy` 逐项为「通过」。`cleanup` 为「通过」或全部无需清理时的「不适用」。每张图从实际验收清单带入 `sha256`、`status`（通过）及已匿名打开核过的 `public_url`。 |
| 最终标签 | `tag_market` 和 `tag_metric` 指明目标市场与可比指标口径。`tag_evidence` 用最终 13 个完整原词作键，每项写 `market`、`metric`、`source`、`date`（YYYY-MM-DD）、`searches`（原值）。已按[店主要求](listing-rules.md#tags)核实才写 `final_tags_verified: true`。整数和明确区间按保守下界验算，如 500+ 不计入超过 500。未知值不放行。 |
| V2 交接字段（适用时） | `brand_profile` 标明当前店铺配置版本；`handoff_v2` 至少含 `brand_positioning`、`maker_status`、`source_evidence`、`cultural_evidence`、`gift_relationships`、`display_after_gifting`、`included_items_verified`、`not_included_or_unverified`、`option_examples_verified` 与 `claim_boundary`。若 `claim_boundary` 提供禁用短语，最终可复制文案与 ALT 中不得出现。 |
| 视频 | `video` 对象的 `type` 为「实拍」或「照片轮播」，记录 `status`（通过）与成片 `sha256`。单独交付用 `--video`。包内视频另记 `file`（根层文件名，如 `listing.mp4`），可省略 `--video`。两处都交时摘要必须相同。轮播另记 `reason`，说明店主确认无实拍录像的依据。店主明确不用视频时改用「免交」并记录 `reason`，两条命令均省略 `--video` 及其参数。 |

所有适用项核实后在本次候选包写「正式成品」，分别验证目录和实际 ZIP。失败退回草稿，修正受影响项再打包。两次通过且解包实测无误，才按正式成品交付。脚本只核本地文件和记录，不联网、不代替确认、匿名看图、视频播放及复制实测。

```sh
python3 scripts/check_listing_package.py "$package_dir" "$review_file" --final "$definition_file" --video "$video_file"
python3 scripts/check_listing_package.py "$zip_file" "$review_file" --final "$definition_file" --video "$video_file"
```
