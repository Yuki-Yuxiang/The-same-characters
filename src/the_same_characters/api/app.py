from dataclasses import asdict
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from the_same_characters.ocr.bazi_parser import normalize_bazi
from the_same_characters.service import BaziCommentMatchService


app = FastAPI(
    title="Bazi Comment Matcher",
    description="抓取B站评论区八字图片，匹配相同八字评论并返回跳转链接",
    version="0.1.0",
)


class MatchRequest(BaseModel):
    video_url: str = Field(..., description="B站视频链接（包含BV号）")
    target_bazi: str = Field(..., description="目标八字，如 甲子-乙丑-丙寅-丁卯")
    max_pages: int = Field(default=3, ge=1, le=20)


class MatchResponse(BaseModel):
    normalized_target_bazi: str
    matches: list[dict]


@app.get("/health")
def health() -> dict:
    return {"ok": True}


@app.post("/match", response_model=MatchResponse)
def match_comment(req: MatchRequest) -> MatchResponse:
    normalized = normalize_bazi(req.target_bazi)
    if not normalized:
        raise HTTPException(status_code=400, detail="target_bazi 格式无效，需包含4柱天干地支")

    service = BaziCommentMatchService(workdir=Path(".cache/images"))
    matches = service.run(
        video_url=req.video_url,
        target_bazi=normalized,
        max_pages=req.max_pages,
    )
    return MatchResponse(
        normalized_target_bazi=normalized,
        matches=[asdict(m) for m in matches],
    )
