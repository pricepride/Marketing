import logging
from typing import List, Optional
from urllib.parse import quote

import config
from models import Post
from .base import BaseCrawler

logger = logging.getLogger(__name__)

NAVER_BLOG_SEARCH_URL = "https://openapi.naver.com/v1/search/blog.json"
NAVER_NEWS_SEARCH_URL = "https://openapi.naver.com/v1/search/news.json"


class NaverBlogCrawler(BaseCrawler):
    platform = "naver_blog"

    def __init__(self):
        super().__init__()
        self.client_id = config.NAVER_CLIENT_ID
        self.client_secret = config.NAVER_CLIENT_SECRET
        if not self.client_id or not self.client_secret:
            logger.warning("NAVER_CLIENT_ID 또는 NAVER_CLIENT_SECRET이 설정되지 않았습니다.")

    def _naver_headers(self) -> dict:
        return {
            "X-Naver-Client-Id": self.client_id,
            "X-Naver-Client-Secret": self.client_secret,
        }

    def search(self, keyword: str, count: int = 10) -> List[Post]:
        return self.search_blog(keyword, count)

    def search_blog(self, keyword: str, count: int = 10) -> List[Post]:
        if not self.client_id:
            logger.error("Naver API 키가 필요합니다.")
            return []

        posts = []
        start = 1
        display = min(count, 100)

        while len(posts) < count:
            params = {
                "query": keyword,
                "display": min(display, count - len(posts)),
                "start": start,
                "sort": "sim",
            }
            resp = self._get(NAVER_BLOG_SEARCH_URL, params=params, headers=self._naver_headers())
            if not resp:
                break

            data = resp.json()
            items = data.get("items", [])
            if not items:
                break

            for item in items:
                post_id = item.get("link", "").split("blogId=")[-1] if "blogId=" in item.get("link", "") else item.get("link", "")
                posts.append(Post(
                    platform=self.platform,
                    post_id=post_id,
                    url=item.get("link", ""),
                    title=_strip_html(item.get("title", "")),
                    content=_strip_html(item.get("description", "")),
                    author=item.get("bloggername", ""),
                    author_url=item.get("bloggerlink", ""),
                    published_at=item.get("postdate", ""),
                ))

            total = data.get("total", 0)
            if start + display > total:
                break
            start += display

        logger.info(f"[Naver Blog] '{keyword}' 검색 결과: {len(posts)}개")
        return posts

    def search_news(self, keyword: str, count: int = 10) -> List[Post]:
        if not self.client_id:
            logger.error("Naver API 키가 필요합니다.")
            return []

        posts = []
        params = {
            "query": keyword,
            "display": min(count, 100),
            "sort": "date",
        }
        resp = self._get(NAVER_NEWS_SEARCH_URL, params=params, headers=self._naver_headers())
        if not resp:
            return []

        for item in resp.json().get("items", []):
            posts.append(Post(
                platform="naver_news",
                post_id=item.get("link", ""),
                url=item.get("originallink", item.get("link", "")),
                title=_strip_html(item.get("title", "")),
                content=_strip_html(item.get("description", "")),
                author=item.get("author", ""),
                published_at=item.get("pubDate", ""),
            ))

        logger.info(f"[Naver News] '{keyword}' 검색 결과: {len(posts)}개")
        return posts

    def get_post(self, post_id: str) -> Optional[Post]:
        # Naver Open API는 개별 포스트 조회를 지원하지 않음
        logger.warning("[Naver Blog] 개별 포스트 조회는 지원되지 않습니다.")
        return None


def _strip_html(text: str) -> str:
    """HTML 태그 제거"""
    import re
    return re.sub(r"<[^>]+>", "", text).strip()
