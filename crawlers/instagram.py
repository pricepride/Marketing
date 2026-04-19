import logging
import re
from typing import List, Optional
from urllib.parse import urlencode

import config
from models import Post
from .base import BaseCrawler

logger = logging.getLogger(__name__)

# Instagram Basic Display API
INSTAGRAM_MEDIA_URL = "https://graph.instagram.com/me/media"
INSTAGRAM_MEDIA_DETAIL_URL = "https://graph.instagram.com/{media_id}"

# Instagram Graph API (비즈니스 계정용 해시태그 검색)
GRAPH_HASHTAG_SEARCH = "https://graph.facebook.com/v19.0/ig_hashtag_search"
GRAPH_HASHTAG_MEDIA = "https://graph.facebook.com/v19.0/{hashtag_id}/top_media"


class InstagramCrawler(BaseCrawler):
    platform = "instagram"

    def __init__(self):
        super().__init__()
        self.access_token = config.INSTAGRAM_ACCESS_TOKEN
        if not self.access_token:
            logger.warning("INSTAGRAM_ACCESS_TOKEN이 설정되지 않았습니다.")

    def get_my_media(self, count: int = 10) -> List[Post]:
        """내 계정 미디어 조회 (Basic Display API)"""
        if not self.access_token:
            logger.error("Instagram Access Token이 필요합니다.")
            return []

        params = {
            "fields": "id,caption,media_type,media_url,thumbnail_url,permalink,timestamp,like_count,comments_count",
            "limit": min(count, 100),
            "access_token": self.access_token,
        }
        resp = self._get(INSTAGRAM_MEDIA_URL, params=params)
        if not resp:
            return []

        posts = []
        for item in resp.json().get("data", []):
            tags = re.findall(r"#(\w+)", item.get("caption", "") or "")
            posts.append(Post(
                platform=self.platform,
                post_id=item["id"],
                url=item.get("permalink", ""),
                content=item.get("caption", ""),
                published_at=item.get("timestamp", ""),
                likes=item.get("like_count", 0),
                comments=item.get("comments_count", 0),
                images=[item.get("media_url") or item.get("thumbnail_url", "")],
                tags=tags,
                extra={"media_type": item.get("media_type", "")},
            ))

        logger.info(f"[Instagram] 내 미디어: {len(posts)}개")
        return posts

    def search(self, keyword: str, count: int = 10) -> List[Post]:
        """
        Instagram Graph API를 사용한 해시태그 검색 (비즈니스/크리에이터 계정 필요).
        일반 계정의 경우 get_my_media()를 사용하세요.
        """
        if not self.access_token:
            logger.error("Instagram Access Token이 필요합니다.")
            return []

        hashtag = keyword.lstrip("#")

        # 해시태그 ID 조회
        params = {"user_id": "me", "q": hashtag, "access_token": self.access_token}
        resp = self._get(GRAPH_HASHTAG_SEARCH, params=params)
        if not resp:
            return []

        hashtag_data = resp.json().get("data", [])
        if not hashtag_data:
            logger.warning(f"[Instagram] 해시태그 '{hashtag}'를 찾을 수 없습니다.")
            return []

        hashtag_id = hashtag_data[0]["id"]

        # 해시태그 미디어 조회
        media_params = {
            "fields": "id,caption,media_type,media_url,permalink,timestamp,like_count,comments_count",
            "limit": min(count, 50),
            "access_token": self.access_token,
        }
        resp = self._get(GRAPH_HASHTAG_MEDIA.format(hashtag_id=hashtag_id), params=media_params)
        if not resp:
            return []

        posts = []
        for item in resp.json().get("data", []):
            tags = re.findall(r"#(\w+)", item.get("caption", "") or "")
            posts.append(Post(
                platform=self.platform,
                post_id=item["id"],
                url=item.get("permalink", ""),
                content=item.get("caption", ""),
                published_at=item.get("timestamp", ""),
                likes=item.get("like_count", 0),
                comments=item.get("comments_count", 0),
                images=[item.get("media_url", "")],
                tags=tags,
                extra={"media_type": item.get("media_type", ""), "hashtag": hashtag},
            ))

        logger.info(f"[Instagram] '#{hashtag}' 검색 결과: {len(posts)}개")
        return posts

    def get_post(self, post_id: str) -> Optional[Post]:
        if not self.access_token:
            return None
        params = {
            "fields": "id,caption,media_type,media_url,permalink,timestamp,like_count,comments_count",
            "access_token": self.access_token,
        }
        resp = self._get(INSTAGRAM_MEDIA_DETAIL_URL.format(media_id=post_id), params=params)
        if not resp:
            return None
        item = resp.json()
        tags = re.findall(r"#(\w+)", item.get("caption", "") or "")
        return Post(
            platform=self.platform,
            post_id=post_id,
            url=item.get("permalink", ""),
            content=item.get("caption", ""),
            published_at=item.get("timestamp", ""),
            likes=item.get("like_count", 0),
            comments=item.get("comments_count", 0),
            images=[item.get("media_url", "")],
            tags=tags,
        )
