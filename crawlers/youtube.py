import logging
from typing import List, Optional

import config
from models import Post
from .base import BaseCrawler

logger = logging.getLogger(__name__)

YOUTUBE_SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"
YOUTUBE_VIDEO_URL = "https://www.googleapis.com/youtube/v3/videos"


class YouTubeCrawler(BaseCrawler):
    platform = "youtube"

    def __init__(self):
        super().__init__()
        self.api_key = config.YOUTUBE_API_KEY
        if not self.api_key:
            logger.warning("YOUTUBE_API_KEY가 설정되지 않았습니다.")

    def search(self, keyword: str, count: int = 10) -> List[Post]:
        if not self.api_key:
            logger.error("YouTube API 키가 필요합니다.")
            return []

        posts = []
        page_token = None
        fetched = 0

        while fetched < count:
            batch = min(count - fetched, 50)
            params = {
                "part": "snippet",
                "q": keyword,
                "type": "video",
                "maxResults": batch,
                "key": self.api_key,
                "order": "relevance",
            }
            if page_token:
                params["pageToken"] = page_token

            resp = self._get(YOUTUBE_SEARCH_URL, params=params)
            if not resp:
                break

            data = resp.json()
            items = data.get("items", [])
            if not items:
                break

            video_ids = [item["id"]["videoId"] for item in items if item.get("id", {}).get("videoId")]
            stats = self._get_video_stats(video_ids)

            for item in items:
                vid = item.get("id", {}).get("videoId")
                if not vid:
                    continue
                snippet = item.get("snippet", {})
                stat = stats.get(vid, {})
                post = Post(
                    platform=self.platform,
                    post_id=vid,
                    url=f"https://www.youtube.com/watch?v={vid}",
                    title=snippet.get("title"),
                    content=snippet.get("description"),
                    author=snippet.get("channelTitle"),
                    author_url=f"https://www.youtube.com/channel/{snippet.get('channelId', '')}",
                    published_at=snippet.get("publishedAt"),
                    likes=int(stat.get("likeCount", 0)),
                    comments=int(stat.get("commentCount", 0)),
                    views=int(stat.get("viewCount", 0)),
                    images=[snippet.get("thumbnails", {}).get("high", {}).get("url", "")],
                    tags=snippet.get("tags", []) if isinstance(snippet.get("tags"), list) else [],
                )
                posts.append(post)
                fetched += 1

            page_token = data.get("nextPageToken")
            if not page_token:
                break

        logger.info(f"[YouTube] '{keyword}' 검색 결과: {len(posts)}개")
        return posts

    def _get_video_stats(self, video_ids: List[str]) -> dict:
        if not video_ids:
            return {}
        params = {
            "part": "statistics",
            "id": ",".join(video_ids),
            "key": self.api_key,
        }
        resp = self._get(YOUTUBE_VIDEO_URL, params=params)
        if not resp:
            return {}
        stats = {}
        for item in resp.json().get("items", []):
            stats[item["id"]] = item.get("statistics", {})
        return stats

    def get_post(self, post_id: str) -> Optional[Post]:
        if not self.api_key:
            return None
        params = {
            "part": "snippet,statistics",
            "id": post_id,
            "key": self.api_key,
        }
        resp = self._get(YOUTUBE_VIDEO_URL, params=params)
        if not resp:
            return None
        items = resp.json().get("items", [])
        if not items:
            return None
        item = items[0]
        snippet = item.get("snippet", {})
        stat = item.get("statistics", {})
        return Post(
            platform=self.platform,
            post_id=post_id,
            url=f"https://www.youtube.com/watch?v={post_id}",
            title=snippet.get("title"),
            content=snippet.get("description"),
            author=snippet.get("channelTitle"),
            author_url=f"https://www.youtube.com/channel/{snippet.get('channelId', '')}",
            published_at=snippet.get("publishedAt"),
            likes=int(stat.get("likeCount", 0)),
            comments=int(stat.get("commentCount", 0)),
            views=int(stat.get("viewCount", 0)),
            images=[snippet.get("thumbnails", {}).get("high", {}).get("url", "")],
            tags=snippet.get("tags", []) if isinstance(snippet.get("tags"), list) else [],
        )

    def get_channel_videos(self, channel_id: str, count: int = 10) -> List[Post]:
        """채널의 최신 동영상 목록 조회"""
        if not self.api_key:
            return []
        params = {
            "part": "snippet",
            "channelId": channel_id,
            "type": "video",
            "order": "date",
            "maxResults": min(count, 50),
            "key": self.api_key,
        }
        resp = self._get(YOUTUBE_SEARCH_URL, params=params)
        if not resp:
            return []

        posts = []
        items = resp.json().get("items", [])
        video_ids = [i["id"]["videoId"] for i in items if i.get("id", {}).get("videoId")]
        stats = self._get_video_stats(video_ids)

        for item in items:
            vid = item.get("id", {}).get("videoId")
            if not vid:
                continue
            snippet = item.get("snippet", {})
            stat = stats.get(vid, {})
            posts.append(Post(
                platform=self.platform,
                post_id=vid,
                url=f"https://www.youtube.com/watch?v={vid}",
                title=snippet.get("title"),
                content=snippet.get("description"),
                author=snippet.get("channelTitle"),
                published_at=snippet.get("publishedAt"),
                likes=int(stat.get("likeCount", 0)),
                comments=int(stat.get("commentCount", 0)),
                views=int(stat.get("viewCount", 0)),
            ))
        logger.info(f"[YouTube] 채널 '{channel_id}' 동영상: {len(posts)}개")
        return posts
