from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Optional
from datetime import datetime


class PostType(Enum):
    INSTAGRAM = "instagram"
    YOUTUBE = "youtube"
    NAVER_BLOG = "naver_blog"
    TWITTER = "twitter"


@dataclass
class Post:
    platform: str
    post_id: str
    url: str
    title: Optional[str] = None
    content: Optional[str] = None
    author: Optional[str] = None
    author_url: Optional[str] = None
    published_at: Optional[str] = None
    likes: int = 0
    comments: int = 0
    shares: int = 0
    views: int = 0
    tags: list = field(default_factory=list)
    images: list = field(default_factory=list)
    crawled_at: str = field(default_factory=lambda: datetime.now().isoformat())
    extra: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        return asdict(self)
