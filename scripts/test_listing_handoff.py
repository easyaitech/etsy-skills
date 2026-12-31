"""Exercise the local review/final split with isolated, synthetic listing files."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "etsy-listing-builder" / "scripts"))
try:
    from check_listing_description import QUESTIONS
    from check_listing_package import validate, search_floor
finally:
    sys.path.pop(0)


def digest(content):
    return hashlib.sha256(content).hexdigest()


class HandoffTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.package = root / "package"
        (self.package / "images").mkdir(parents=True)
        self.definition = root / "product-definition.md"
        self.definition.write_text("Brooch only", encoding="utf-8")
        self.video = root / "clip.mp4"
        self.video.write_bytes(b"fixture video bytes")
        (self.package / "images/01.jpg").write_bytes(b"fixture image bytes")
        tags = [f"sample {i}" for i in range(13)]
        description = "One brooch."
        self.review = dict(sha256=digest(description.encode()), details={"quantity": description},
                           questions={k: description for k in QUESTIONS})
        self.data = dict(
            title="Brooch " + "x" * 126, category_hint="Jewelry", description=description,
            materials=["Bamboo"], variations=[], dimensions=[], personalization=[],
            field_notes=dict(variations="Single", dimensions="Test", personalization="None"),
            images=[dict(file="images/01.jpg", alt="Bamboo brooch", status="通过",
                          public_url="https://storage.googleapis.com/fublessings-etsy-listing-images/item/v1/01.jpg",
                          sha256=digest(b"fixture image bytes"))],
            tags=tags, tag_market="US", tag_metric="monthly", final_tags_verified=True,
            tag_evidence={t: dict(market="US", metric="monthly", source="fixture", date="2026-01-01",
                                   searches=501 if i < 10 else 50) for i, t in enumerate(tags)},
            status=dict(definition="通过", copy="通过", visual="通过", platform="通过", cleanup="不适用"),
            delivery_status="正式成品", pending=[], definition_sha256=digest(self.definition.read_bytes()),
            video=dict(type="实拍", status="通过", sha256=digest(self.video.read_bytes())),
            brand_profile="fublessings-etsy-v2",
            handoff_v2=dict(
                brand_positioning="cross-cultural gifting",
                maker_status="procured item",
                source_evidence="Supplier listing and approved purchase sample",
                cultural_evidence=["Butterfly brooch shape is visible in the final product photo"],
                gift_relationships=["Gift from a friend or partner"],
                display_after_gifting=["Wear on a coat or pin to a fabric bag"],
                included_items_verified=["One brooch"],
                not_included_or_unverified=["Gift envelope"],
                option_examples_verified=["Single brooch only"],
                claim_boundary=dict(
                    notes=["Do not claim studio-made or Sun Lina handmade origin"],
                    blocked_phrases=["gift envelope included"],
                ),
            ))
        fields = {"title-copy": self.data["title"], "description-copy": description, "category-copy": "Jewelry",
                  "tags-copy": ", ".join(tags), "material-0": "Bamboo", "alt-01": "Bamboo brooch"}
        page = '<img src="images/01.jpg" alt="Bamboo brooch">' + "".join(
            f'<pre id="{k}">{v}</pre><button data-copy="{k}"></button>' for k, v in fields.items())
        (self.package / "listing.html").write_text(page, encoding="utf-8")

    def check(self, final=True, with_video=True, zipped=False):
        (self.package / "listing-data.json").write_text(json.dumps(self.data), encoding="utf-8")
        path = self.package
        if zipped:
            path = self.package.parent / "current.zip"
            with zipfile.ZipFile(path, "w") as archive:
                for item in self.package.rglob("*"):
                    if item.is_file():
                        archive.write(item, item.relative_to(self.package))
        with contextlib.redirect_stdout(io.StringIO()):
            validate(path, self.review, final=self.definition if final else None,
                     video=self.video if final and with_video else None)

    def set_title(self, title):
        page = self.package / "listing.html"
        page.write_text(page.read_text().replace(self.data["title"], title))
        self.data["title"] = title

    def test_title_symbol_limits(self):
        title = self.data["title"]
        self.set_title(title + " % & :")
        self.check()
        for symbol in "%&:":
            with self.subTest(symbol=symbol):
                self.set_title(title + symbol * 2)
                with self.assertRaisesRegex(ValueError, f"符号 {symbol} 超过 1 次"):
                    self.check()

    def test_tag_rejects_comma(self):
        self.data["tags"][0] = "sample,0"
        self.data["tag_evidence"]["sample,0"] = self.data["tag_evidence"].pop("sample 0")
        page = self.package / "listing.html"
        page.write_text(page.read_text().replace("sample 0", "sample,0"))
        with self.assertRaisesRegex(ValueError, "半角逗号"):
            self.check()

    def test_final_gallery_paths(self):
        bucket = "https://storage.googleapis.com/fublessings-etsy-listing-images/"
        for path in ("item/v1/01.jpg", "item/final/v1/01.jpg"):
            with self.subTest(path=path):
                self.data["images"][0]["public_url"] = bucket + path
                self.check()
        for path in ("item/01.jpg", "item/final/v1/sub/01.jpg", "item/../01.jpg", "item/final/v1/.."):
            with self.subTest(path=path):
                self.data["images"][0]["public_url"] = bucket + path
                with self.assertRaisesRegex(ValueError, "本店公开链接"):
                    self.check()

    def test_missing_v2_handoff_in_final_and_draft(self):
        del self.data["brand_profile"], self.data["handoff_v2"]
        with self.assertRaisesRegex(ValueError, "brand_profile 与 handoff_v2"):
            self.check()
        self.data["delivery_status"] = "草稿"
        self.check(final=False)

    def test_procured_item_maker_claims(self):
        title = self.data["title"][:105]
        for claim in ("handcrafted by Sun Lina", "hand-made by Sun Lina", "hand-crafted by Sun Lina",
                      "made by Sun Lina", "handcrafted in our workshop", "hand-crafted in our workshop",
                      "made in our workshop"):
            with self.subTest(claim=claim):
                self.set_title(title + " " + claim)
                with self.assertRaisesRegex(ValueError, "maker_status=procured item"):
                    self.check()

    def test_title_limits(self):
        for size in (74, 99, 100, 119, 120, 129, 130, 140, 141):
            with self.subTest(size=size):
                self.set_title("x" * size)
                self.data["delivery_status"] = "正式成品"
                self.data.pop("title_exception_reason", None)
                if size > 140:
                    self.data["title_exception_reason"] = "保留原题"
                    with self.assertRaisesRegex(ValueError, "超过 140"):
                        self.check()
                elif size < 120:
                    for reason in (None, " ", "TBD"):
                        self.data["title_exception_reason"] = reason
                        with self.assertRaisesRegex(ValueError, "title_exception_reason"):
                            self.check()
                    self.data["title_exception_reason"] = "店主已确认原标题，本次仅替换图片"
                    self.check(zipped=True)
                    del self.data["title_exception_reason"]
                    self.data["delivery_status"] = "草稿"
                    self.check(final=False)
                else:
                    self.check()

    def test_directory_and_zip(self):
        self.check()
        self.check(zipped=True)
        with self.assertRaisesRegex(ValueError, "须用 --final"):
            self.check(final=False)

    def test_review_does_not_grant_final_status(self):
        for stage in ("待确认", "草稿", None):
            self.data["delivery_status"] = stage
            self.check(final=False)
            with self.assertRaisesRegex(ValueError, "不能作为正式"):
                self.check()

    def test_changed_option_invalidates_old_package(self):
        self.definition.write_text("Brooch only or brooch with chain", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "当前商品定义"):
            self.check(zipped=True)

    def test_missing_evidence(self):
        for obj, key, new in [(self.data, "pending", ["确认套装"]),
                              (self.data["status"], "platform", "待核"),
                              (self.data["status"], "cleanup", "待处理"),
                              (self.data["images"][0], "status", "修订待确认"),
                              (self.data["images"][0], "public_url", "未上传"),
                              (self.data, "final_tags_verified", False),
                              (self.data, "tag_evidence", {}),
                              (self.data, "tag_market", "CA"),
                              (self.data, "tag_metric", "different period"),
                              (self.data["tag_evidence"]["sample 0"], "searches", "500+"),
                              (self.data["tag_evidence"]["sample 12"], "searches", 49)]:
            with self.subTest(key=key):
                old, obj[key] = obj[key], new
                with self.assertRaises(ValueError):
                    self.check()
                obj[key] = old

    def test_v2_handoff_boundaries(self):
        self.check()
        page = self.package / "listing.html"
        base_description = "One brooch."

        self.data["description"] = "One brooch. Handmade by Sun Lina."
        page.write_text(page.read_text().replace(base_description, self.data["description"]), encoding="utf-8")
        self.review["sha256"] = digest(self.data["description"].encode())
        self.review["details"]["quantity"] = self.data["description"]
        self.review["questions"] = {k: self.data["description"] for k in QUESTIONS}
        with self.assertRaisesRegex(ValueError, "maker_status"):
            self.check()
        page.write_text(page.read_text().replace(self.data["description"], base_description), encoding="utf-8")

        self.data["description"] = "One brooch. gift envelope included."
        page.write_text(page.read_text().replace(base_description, self.data["description"]), encoding="utf-8")
        self.review["sha256"] = digest(self.data["description"].encode())
        self.review["details"]["quantity"] = self.data["description"]
        self.review["questions"] = {k: self.data["description"] for k in QUESTIONS}
        with self.assertRaisesRegex(ValueError, "claim_boundary"):
            self.check()
        page.write_text(page.read_text().replace(self.data["description"], base_description), encoding="utf-8")

        self.data["description"] = "One brooch."
        self.review["sha256"] = digest(self.data["description"].encode())
        self.review["details"]["quantity"] = self.data["description"]
        self.review["questions"] = {k: self.data["description"] for k in QUESTIONS}
        self.data["handoff_v2"]["included_items_verified"] = ["One brooch", "Gift envelope"]
        with self.assertRaisesRegex(ValueError, "included_items_verified"):
            self.check()

    def test_v2_handoff_allows_explicit_empty_optional_lists(self):
        for key in ("not_included_or_unverified", "option_examples_verified"):
            with self.subTest(key=key):
                self.data["handoff_v2"][key] = []
                self.check()
                self.data["handoff_v2"][key] = ["Gift envelope"] if key == "not_included_or_unverified" else ["Single brooch only"]
        self.data["handoff_v2"]["not_included_or_unverified"] = []
        self.data["handoff_v2"]["option_examples_verified"] = []
        self.check()

    def test_v2_handoff_optional_lists_still_require_valid_list_values(self):
        for key in ("not_included_or_unverified", "option_examples_verified"):
            original = list(self.data["handoff_v2"][key])
            for new in (None, "", ["", "Gift envelope"]):
                with self.subTest(key=key, new=new):
                    self.data["handoff_v2"][key] = new
                    with self.assertRaisesRegex(ValueError, key):
                        self.check()
            del self.data["handoff_v2"][key]
            with self.assertRaisesRegex(ValueError, key):
                self.check()
            self.data["handoff_v2"][key] = original

    def test_v2_handoff_other_required_collections_stay_non_empty(self):
        for key in ("cultural_evidence", "gift_relationships", "display_after_gifting", "included_items_verified"):
            original = list(self.data["handoff_v2"][key])
            with self.subTest(key=key):
                self.data["handoff_v2"][key] = []
                with self.assertRaisesRegex(ValueError, key):
                    self.check()
                self.data["handoff_v2"][key] = original

    def test_video_and_waiver(self):
        with self.assertRaisesRegex(ValueError, "商品视频"):
            self.check(with_video=False)
        self.data["video"]["type"] = "照片轮播"
        with self.assertRaisesRegex(ValueError, "录像"):
            self.check()
        self.data["video"]["reason"] = "店主确认没有实拍录像"
        self.check()
        self.data["video"] = {"type": "免交"}
        with self.assertRaisesRegex(ValueError, "明确指示"):
            self.check(with_video=False)
        self.data["video"]["reason"] = "店主指定本款不用视频"
        self.check(with_video=False, zipped=True)

    def test_embedded_video(self):
        embedded = self.package / "listing.mp4"
        embedded.write_bytes(self.video.read_bytes())
        with self.assertRaisesRegex(ValueError, "清单外"):
            self.check(zipped=True)
        self.data["video"]["file"] = embedded.name
        self.check(with_video=False)
        self.check(zipped=True)
        self.video.write_bytes(b"another clip")
        with self.assertRaisesRegex(ValueError, "商品视频"):
            self.check()
        embedded.write_bytes(b"another clip")
        with self.assertRaisesRegex(ValueError, "包内商品视频"):
            self.check(with_video=False, zipped=True)

    def test_conservative_bound(self):
        for raw, lower in [("50–100", 50), ("500+", 500), (">500", 501), ("1,000", 1000)]:
            self.assertEqual(search_floor(raw), lower)
        for raw in ("Unknown", None, "100-50", "5,00", "<50"):
            with self.assertRaises(ValueError):
                search_floor(raw)
