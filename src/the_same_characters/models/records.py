from dataclasses import dataclass, field


@dataclass
class CommentImageRecord:
    comment_id: int
    user_id: int
    username: str
    message: str
    jump_url: str
    image_urls: list[str] = field(default_factory=list)


@dataclass
class MatchResult:
    comment_id: int
    username: str
    bazi: str
    jump_url: str
