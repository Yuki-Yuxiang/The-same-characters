from __future__ import annotations

from urllib.parse import urlparse

import requests

from the_same_characters.models import CommentImageRecord


class BilibiliCommentCrawler:
    REPLY_API = "https://api.bilibili.com/x/v2/reply/main"

    def __init__(self, session: requests.Session | None = None, timeout: int = 12):
        self.session = session or requests.Session()
        self.timeout = timeout

    def parse_video_id(self, video_url: str) -> str:
        path_parts = [part for part in urlparse(video_url).path.split("/") if part]
        for part in path_parts:
            if part.startswith("BV"):
                return part
        raise ValueError("无法从视频链接中提取BV号")

    def fetch_comments_with_images(self, video_url: str, max_pages: int = 3) -> list[CommentImageRecord]:
        bvid = self.parse_video_id(video_url)
        next_offset = ""
        records: list[CommentImageRecord] = []

        for _ in range(max_pages):
            params = {
                "type": 1,
                "mode": 3,
                "oid": bvid,
                "next": next_offset,
                "ps": 20,
            }
            response = self.session.get(self.REPLY_API, params=params, timeout=self.timeout)
            response.raise_for_status()
            payload = response.json()
            data = payload.get("data") or {}
            replies = (data.get("replies") or [])

            for reply in replies:
                picture_urls = self._extract_picture_urls(reply)
                if not picture_urls:
                    continue

                rpid = int(reply.get("rpid", 0))
                mid = int(reply.get("mid", 0))
                uname = ((reply.get("member") or {}).get("uname") or "")
                message = ((reply.get("content") or {}).get("message") or "")
                jump = f"https://www.bilibili.com/video/{bvid}?t=0&p=1#reply{rpid}"
                records.append(
                    CommentImageRecord(
                        comment_id=rpid,
                        user_id=mid,
                        username=uname,
                        message=message,
                        jump_url=jump,
                        image_urls=picture_urls,
                    )
                )

            next_offset = str((data.get("cursor") or {}).get("next") or "")
            if not next_offset:
                break

        return records

    def _extract_picture_urls(self, reply: dict) -> list[str]:
        content = reply.get("content") or {}
        pictures = content.get("pictures") or []
        urls: list[str] = []
        for picture in pictures:
            img_src = picture.get("img_src")
            if img_src:
                if img_src.startswith("//"):
                    img_src = f"https:{img_src}"
                urls.append(img_src)
        return urls
