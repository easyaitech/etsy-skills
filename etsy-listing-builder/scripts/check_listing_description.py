"""Compare a delivered Etsy description with its independent editorial review."""
import hashlib
import json
import argparse
import zipfile
from html.parser import HTMLParser
from pathlib import Path

QUESTIONS = {
    "Band Width", "Dimensions", "Features", "Form", "Format", "Included Items",
    "Increments", "Marking Type", "Material", "Product Type", "Reusability",
    "Size Range", "Sizing Standard",
}


class CopyField(HTMLParser):
    def __init__(self):
        super().__init__()
        self.fields = []
        self.active = None

    def handle_starttag(self, tag, attrs):
        if self.active:
            raise ValueError("描述字段只允许纯文本")
        if dict(attrs).get("id") == "description-copy":
            if tag not in ("pre", "textarea") or self.active:
                raise ValueError("描述字段需是独立的纯文本 pre 或 textarea")
            self.active = tag
            self.fields.append("")

    def handle_endtag(self, tag):
        if self.active == tag:
            self.active = None

    def handle_data(self, data):
        if self.active:
            self.fields[-1] += data


def verify(package, review):
    if package.is_dir():
        data = (package / "listing-data.json").read_bytes()
        markup = (package / "listing.html").read_bytes()
    else:
        data, markup = read_zip(package)
    description = json.loads(data)["description"]
    page = CopyField()
    page.feed(markup.decode("utf-8"))
    page.close()
    check_content(description, page, review)
    print(package, "通过全文一致性和复核引文检查")


def read_zip(package):
    with zipfile.ZipFile(package) as archive:
        for name in ("listing.html", "listing-data.json"):
            if archive.namelist().count(name) != 1:
                raise ValueError(f"{name} 缺失或重复")
        return archive.read("listing-data.json"), archive.read("listing.html")


def check_content(description, page, review):
    if page.fields != [description] or page.active or not description.strip():
        raise ValueError("HTML 复制字段缺失、重复或与 JSON 不一致")
    if hashlib.sha256(description.encode()).hexdigest() != review["sha256"]:
        raise ValueError("正文与已复核版本不一致，请检查详细稿是否被覆盖")
    if set(review["questions"]) != QUESTIONS or not review["details"]:
        raise ValueError("缺少买家问题或本款关键细节复核记录")
    for group in ("questions", "details"):
        for label, value in review[group].items():
            if group == "questions" and value.startswith(("不适用：", "待核：")):
                if not value.split("：", 1)[1].strip():
                    raise ValueError(f"{label} 缺少理由")
            elif not value.strip() or value not in description:
                raise ValueError(f"正文缺少复核内容 {label}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path, help="填写稿目录或实际交付 ZIP")
    parser.add_argument("review", type=Path, help="独立的描述复核记录")
    args = parser.parse_args()
    try:
        verify(args.package, json.loads(args.review.read_text(encoding="utf-8")))
    except (ValueError, KeyError, OSError, zipfile.BadZipFile) as error:
        parser.error(str(error))
