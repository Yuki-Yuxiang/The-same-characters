from pathlib import Path

from the_same_characters.crawler.bilibili import BilibiliCommentCrawler
from the_same_characters.matcher.bazi_matcher import find_same_bazi
from the_same_characters.models import MatchResult
from the_same_characters.ocr.bazi_parser import normalize_bazi
from the_same_characters.ocr.ocr_service import OCRService
from the_same_characters.utils.image_downloader import download_image


class BaziCommentMatchService:
    def __init__(self, workdir: Path, crawler: BilibiliCommentCrawler | None = None, ocr: OCRService | None = None):
        self.workdir = workdir
        self.crawler = crawler or BilibiliCommentCrawler()
        self.ocr = ocr or OCRService()

    def run(self, video_url: str, target_bazi: str, max_pages: int = 3) -> list[MatchResult]:
        comments = self.crawler.fetch_comments_with_images(video_url=video_url, max_pages=max_pages)
        parsed_records: list[dict] = []

        for comment in comments:
            bazi_value = None
            for image_url in comment.image_urls:
                image_path = download_image(image_url, self.workdir)
                text = self.ocr.read_text(image_path)
                parsed = normalize_bazi(text)
                if parsed:
                    bazi_value = parsed
                    break

            parsed_records.append(
                {
                    "comment_id": comment.comment_id,
                    "username": comment.username,
                    "jump_url": comment.jump_url,
                    "bazi": bazi_value,
                }
            )

        return find_same_bazi(target_bazi=target_bazi, parsed_records=parsed_records)
