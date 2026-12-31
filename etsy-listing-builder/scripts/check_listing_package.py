"""检查 FuBlessings 填写稿和图片，正式成品另核跨阶段交付记录。"""
import argparse
from datetime import date
import hashlib
import json
import re
import zipfile
from html.parser import HTMLParser
from pathlib import Path
from check_listing_description import verify


def require(condition, error):
    if not condition:
        raise ValueError(error)


def valid_text(value, limit=None):
    return (isinstance(value, str) and bool(value.strip()) and value == value.strip()
            and (limit is None or len(value) <= limit)
            and value.lower() not in {"tbd", "todo", "null", "n/a", "placeholder", "待补"})


class Form(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []
        self.fields = {}
        self.buttons = []
        self.active = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "img":
            self.images.append((a.get("src"), a.get("alt")))
        if tag == "button" and "data-copy" in a:
            self.buttons.append(a["data-copy"])
        if tag in ("pre", "textarea") and "id" in a:
            self.active = a["id"]
            require(self.active not in self.fields, "重复字段 " + self.active)
            self.fields[self.active] = ""

    def handle_data(self, data):
        if self.active:
            self.fields[self.active] += data

    def handle_endtag(self, tag):
        if tag in ("pre", "textarea"):
            self.active = None


def check(data, page, assets):
    def field(key, value, limit=None):
        require(valid_text(value, limit), f"{key} 缺失、占位或超过 {limit} 字符")
        require(page.fields.get(key) == value and page.buttons.count(key) == 1,
                f"{key} 的可复制内容或按钮不匹配")

    field("title-copy", data["title"], 140)
    for symbol in ("%", "&", ":"):
        require(data["title"].count(symbol) <= 1,
                f"标题中符号 {symbol} 超过 1 次（Etsy 后台硬限制），请改用 and / or 或删减")
    length = len(data["title"])
    print(f"标题 {length}/140（{length / 140:.1%}），目标 130–140 字符")
    if length < 100:
        print("标题过短，默认不通过，请重写或核实特殊例外")
    elif length < 120:
        print("请重新优化标题并计数，仍不足 120 字符时核实例外")
    elif length < 130:
        print("标题长度可接受，请复查是否遗漏有效关键词")
    field("description-copy", data["description"])
    field("category-copy", data["category_hint"])
    tags = data["tags"]
    require(len(tags) == 13 and all(valid_text(t, 20) for t in tags)
            and len({t.casefold() for t in tags}) == 13, "检查标签数量、长度和重复")
    require(all("," not in t for t in tags), "标签不能包含半角逗号")
    field("tags-copy", ", ".join(tags))
    for group in ("materials", "variations", "dimensions", "personalization"):
        items = data[group]
        require(isinstance(items, list) and (items or valid_text(data["field_notes"].get(group))),
                f"{group} 缺少内容或不适用依据")
    for index, material in enumerate(data["materials"]):
        field(f"material-{index}", material)
    for index, variant in enumerate(data["variations"]):
        field(f"variant-{index}", variant["name"], 20)
        options = variant["options"]
        require(options and len(set(o.casefold() for o in options)) == len(options),
                "变体选项空白或重复")
        for number, option in enumerate(options):
            field(f"option-{index}-{number}", option, 20)
    if "color_options" in data:
        require(any(v["options"] == data["color_options"] for v in data["variations"]),
                "颜色选项与变体不一致")
    for group in ("dimensions", "personalization"):
        for index, item in enumerate(data[group]):
            require(valid_text(item["label"]), f"{group} 缺少字段名或单位")
            field(f"{group}-{index}", item["value"])
    images = data["images"]
    require(images and len(assets) == len(images) == len(page.images), "图片数量不一致或缺图")
    seen = set()
    for number, image in enumerate(images, 1):
        name, alt = image["file"], image["alt"]
        require(name in assets and name not in seen and assets[name]
                and hashlib.sha256(assets[name]).hexdigest() == image["sha256"], f"图片错配 {name}")
        seen.add(name)
        field(f"alt-{number:02}", alt, 250)
        require(re.search("[A-Za-z]", alt) and alt != Path(name).name
                and page.images[number-1] == (name, alt), f"图序或 ALT 错误 {name}")


def search_floor(raw):
    """Conservative lower bound for integer counts and common provider ranges."""
    number = r"(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)"
    m = re.fullmatch(rf"(>=|>|≥)?\s*({number})(?:\s*[-–]\s*({number})|(\+))?", str(raw).strip())
    require(m and not (m[1] and (m[3] or m[4])), f"无法核实搜索量 {raw!r}")
    low = int(m[2].replace(",", ""))
    require(not m[3] or int(m[3].replace(",", "")) >= low, "搜索量区间顺序错误")
    return low + (m[1] == ">")


def check_tags(data):
    evidence = data.get("tag_evidence")
    require(isinstance(evidence, dict) and set(evidence) == set(data["tags"]),
            "最终 Tags 与逐词证据不一致")
    require(data.get("final_tags_verified") is True, "Tags 尚未核实")
    high = 0
    for tag, row in evidence.items():
        require(isinstance(row, dict) and valid_text(row.get("source")),
                f"{tag} 缺少来源")
        for key in ("market", "metric"):
            require(valid_text(row.get(key)) and row[key] == data.get("tag_" + key),
                    f"{tag} 的 {key} 与目标数据口径不符")
        require(valid_text(row.get("date")), f"{tag} 缺少观察日期")
        observed = date.fromisoformat(row["date"])
        require(observed <= date.today(), f"{tag} 观察日期在未来")
        if (date.today() - observed).days >= 30:
            print(f"提示：{tag} 搜索量观察日期 {row['date']} 已满 30 天，建议确认是否需刷新")
        count = search_floor(row.get("searches"))
        require(count >= 50, f"{tag} 搜索量不能证实达到 50")
        high += count > 500
    require(high >= 10, f"仅 {high} 个标签可证实搜索量超过 500，至少需要 10 个")


def collect_copy_text(data):
    parts = [data["title"], data["description"], data["category_hint"]]
    for group in ("tags", "materials"):
        parts.extend(data.get(group, []))
    for variant in data.get("variations", []):
        parts.append(variant["name"])
        parts.extend(variant["options"])
    for group in ("dimensions", "personalization"):
        for item in data.get(group, []):
            parts.append(item["label"])
            parts.append(item["value"])
    for image in data.get("images", []):
        parts.append(image["alt"])
    return "\n".join(parts).casefold()


def check_v2_handoff(data, *, required=False):
    profile = data.get("brand_profile")
    handoff = data.get("handoff_v2")
    if not profile and not handoff:
        require(not required, "正式成品须提供 brand_profile 与 handoff_v2 交接记录")
        return
    require(valid_text(profile), "brand_profile 缺失或无效")
    require(isinstance(handoff, dict), "handoff_v2 缺失或格式错误")
    for key in ("brand_positioning", "maker_status", "source_evidence"):
        require(valid_text(handoff.get(key)), f"handoff_v2.{key} 缺失")
    for key in ("cultural_evidence", "gift_relationships", "display_after_gifting",
                "included_items_verified"):
        values = handoff.get(key)
        require(isinstance(values, list) and values and all(valid_text(v) for v in values),
                f"handoff_v2.{key} 缺失或为空")
    for key in ("not_included_or_unverified", "option_examples_verified"):
        values = handoff.get(key)
        require(isinstance(values, list) and all(valid_text(v) for v in values),
                f"handoff_v2.{key} 缺失或格式错误")
    boundary = handoff.get("claim_boundary")
    require(isinstance(boundary, dict), "handoff_v2.claim_boundary 缺失或格式错误")
    notes = boundary.get("notes")
    blocked = boundary.get("blocked_phrases")
    require(isinstance(notes, list) and notes and all(valid_text(v) for v in notes),
            "handoff_v2.claim_boundary.notes 缺失")
    require(isinstance(blocked, list) and all(valid_text(v) for v in blocked),
            "handoff_v2.claim_boundary.blocked_phrases 缺失或格式错误")
    included = {item.casefold() for item in handoff["included_items_verified"]}
    excluded = {item.casefold() for item in handoff["not_included_or_unverified"]}
    require(not included & excluded, "同一项不能同时属于 included_items_verified 和 not_included_or_unverified")

    copy_text = collect_copy_text(data)
    for phrase in blocked:
        require(phrase.casefold() not in copy_text, f"命中 claim_boundary 禁止短语：{phrase}")

    maker_status = handoff["maker_status"]
    maker_boundaries = {
        "procured item": [
            "handmade by sun lina",
            "handcrafted by sun lina",
            "hand-made by sun lina",
            "hand-crafted by sun lina",
            "made by sun lina",
            "sun lina handcrafts",
            "crafted in our workshop",
            "handcrafted in our workshop",
            "hand-crafted in our workshop",
            "studio made",
            "made in our studio",
            "made in our workshop",
            "handwritten by sun lina",
        ],
        "mixed, verify by component": [
            "handmade by sun lina",
            "handcrafted by sun lina",
            "hand-made by sun lina",
            "hand-crafted by sun lina",
            "made by sun lina",
            "sun lina handcrafts",
            "crafted in our workshop",
            "handcrafted in our workshop",
            "hand-crafted in our workshop",
            "studio made",
            "made in our studio",
            "made in our workshop",
        ],
    }
    for phrase in maker_boundaries.get(maker_status, []):
        require(phrase not in copy_text, f"maker_status={maker_status} 时不得出现：{phrase}")


def check_file(path, expected, label):
    require(path is not None and path.is_file() and path.stat().st_size,
            f"{label} 缺失或为空")
    require(hashlib.sha256(path.read_bytes()).hexdigest() == expected,
            f"{label} 与验收版本不一致，请复查变更")


def check_final(data, definition, video, files):
    require(data.get("delivery_status") == "正式成品", "草稿、待确认或无整套状态，不能作为正式成品")
    require(data.get("pending") == [], "请先处理或核实未决交付项 pending")
    status = data.get("status")
    for key in ("definition", "visual", "platform", "copy"):
        require(isinstance(status, dict) and status.get(key) == "通过", f"{key} 尚未通过")
    require(status.get("cleanup") in ("通过", "不适用"), "图片清理与复检未通过")
    check_file(definition, data.get("definition_sha256"), "当前商品定义")
    if len(data["title"]) < 120:
        reason = data.get("title_exception_reason")
        require(valid_text(reason), "正式标题不足 120 字符，请优化至 130–140 字符或填写 title_exception_reason")
        print("请人工复核短标题例外依据：", reason)
    check_tags(data)
    links = set()
    for image in data["images"]:
        url = image.get("public_url")
        require(image.get("status") == "通过", f"{image['file']} 尚未验收确认")
        require(
            valid_text(url)
            and re.fullmatch(
                r"https://storage\.googleapis\.com/fublessings-etsy-listing-images/(?:[^/\s?#]+/){2,3}[^/\s?#]+",
                url,
            )
            and "/../" not in url and not url.endswith("/..")
            and url not in links,
            f"{image['file']} 缺少独立的本店公开链接",
        )
        links.add(url)
    clip = data.get("video")
    require(isinstance(clip, dict), "请提供视频验收记录或店主免交依据")
    expected = {im["file"] for im in data["images"]}
    if clip.get("type") == "免交":
        require(video is None and "file" not in clip and valid_text(clip.get("reason")), "免交须记录店主明确指示且不传视频")
    else:
        require(clip.get("type") in ("实拍", "照片轮播") and clip.get("status") == "通过",
                "视频来源或验收未通过")
        if clip["type"] == "照片轮播":
            require(valid_text(clip.get("reason")), "缺少店主无法提供录像的确认依据")
        if "file" in clip:
            name = clip["file"]
            require(valid_text(name) and re.fullmatch(r"[^/\\]+\.[^/\\.]+", name)
                    and files.get(name) and hashlib.sha256(files[name]).hexdigest() == clip.get("sha256"),
                    "包内商品视频缺失或与验收版本不符")
            expected.add(name)
        if video is not None or "file" not in clip:
            check_file(video, clip.get("sha256"), "商品视频")
    require(set(files) == expected, "正式包内有清单外文件")


def validate(path, review, *, final=None, video=None):
    verify(path, review)
    if path.is_dir():
        files = {f.relative_to(path).as_posix(): f.read_bytes()
                 for f in path.rglob("*") if f.is_file()}
    else:
        with zipfile.ZipFile(path) as archive:
            require(len(archive.namelist()) == len(set(archive.namelist())), "ZIP 有重复文件")
            files = {n: archive.read(n) for n in archive.namelist() if not n.endswith("/")}
    page = Form()
    page.feed(files.pop("listing.html").decode())
    page.close()
    data = json.loads(files.pop("listing-data.json"))
    check(data, page, {n: b for n, b in files.items() if n.startswith("images/")})
    check_v2_handoff(data, required=(final is not None))
    if final is not None:
        check_final(data, final, video, files)
        print(path, "正式交付记录与文件一致。另核真实授权、来源、公开访问、播放和复制效果。")
    else:
        require(video is None, "--video 仅与 --final 一起使用")
        require(data.get("delivery_status") != "正式成品", "正式成品须用 --final 核对当前定义及交付记录")
        print(path, len(data["images"]), "张图片及字段通过包内检查，未做正式交付验收")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    parser.add_argument("review", type=Path)
    parser.add_argument("--final", type=Path, metavar="DEFINITION", help="正式验收，传当前已确认定义文件")
    parser.add_argument("--video", type=Path, help="本次交付的视频文件，店主明确免交时省略")
    args = parser.parse_args()
    try:
        validate(args.package, json.loads(args.review.read_text(encoding="utf-8")),
                 final=args.final, video=args.video)
    except (KeyError, TypeError, ValueError, OSError, zipfile.BadZipFile) as error:
        parser.error(str(error))
