import logging
from typing import List, Optional

import config
from models import Post
from .base import BaseCrawler

logger = logging.getLogger(__name__)

TWITTER_SEARCH_URL = "https://api.twitter.com/2/tweets/search/recent"
TWITTER_USER_TWEETS_URL = "https://api.twitter.com/2/users/{user_id}/tweets"
TWITTER_USER_LOOKUP_URL = "https://api.twitter.com/2/users/by/username/{username}"


class TwitterCrawler(BaseCrawler):
    platform = "twitter"

    def __init__(self):
        super().__init__()
        self.bearer_token = config.TWITTER_BEARER_TOKEN
        if not self.bearer_token:
            logger.warning("TWITTER_BEARER_TOKEN이 설정되지 않았습니다.")

    def _auth_headers(self) -> dict:
        return {"Authorization": f"Bearer {self.bearer_token}"}

    def search(self, keyword: str, count: int = 10) -> List[Post]:
        if not self.bearer_token:
            logger.error("Twitter Bearer Token이 필요합니다.")
            return []

        params = {
            "query": f"{keyword} lang:ko -is:retweet",
            "max_results": min(count, 100),
            "tweet.fields": "created_at,public_metrics,entities,author_id",
            "expansions": "author_id",
            "user.fields": "name,username",
        }
        resp = self._get(TWITTER_SEARCH_URL, params=params, headers=self._auth_headers())
        if not resp:
            return []

        data = resp.json()
        tweets = data.get("data", [])
        users = {u["id"]: u for u in data.get("includes", {}).get("users", [])}

        posts = []
        for tweet in tweets:
            metrics = tweet.get("public_metrics", {})
            author_id = tweet.get("author_id", "")
            author = users.get(author_id, {})
            username = author.get("username", "")
            tags = [tag["tag"] for tag in tweet.get("entities", {}).get("hashtags", [])]

            posts.append(Post(
                platform=self.platform,
                post_id=tweet["id"],
                url=f"https://twitter.com/{username}/status/{tweet['id']}",
                content=tweet.get("text", ""),
                author=author.get("name", ""),
                author_url=f"https://twitter.com/{username}",
                published_at=tweet.get("created_at", ""),
                likes=metrics.get("like_count", 0),
                comments=metrics.get("reply_count", 0),
                shares=metrics.get("retweet_count", 0),
                tags=tags,
            ))

        logger.info(f"[Twitter] '{keyword}' 검색 결과: {len(posts)}개")
        return posts

    def get_user_tweets(self, username: str, count: int = 10) -> List[Post]:
        """특정 유저의 최근 트윗 조회"""
        if not self.bearer_token:
            return []

        # 유저 ID 조회
        resp = self._get(
            TWITTER_USER_LOOKUP_URL.format(username=username),
            headers=self._auth_headers(),
        )
        if not resp:
            return []

        user_data = resp.json().get("data", {})
        user_id = user_data.get("id")
        if not user_id:
            return []

        params = {
            "max_results": min(count, 100),
            "tweet.fields": "created_at,public_metrics,entities",
        }
        resp = self._get(
            TWITTER_USER_TWEETS_URL.format(user_id=user_id),
            params=params,
            headers=self._auth_headers(),
        )
        if not resp:
            return []

        posts = []
        for tweet in resp.json().get("data", []):
            metrics = tweet.get("public_metrics", {})
            tags = [tag["tag"] for tag in tweet.get("entities", {}).get("hashtags", [])]
            posts.append(Post(
                platform=self.platform,
                post_id=tweet["id"],
                url=f"https://twitter.com/{username}/status/{tweet['id']}",
                content=tweet.get("text", ""),
                author=user_data.get("name", username),
                author_url=f"https://twitter.com/{username}",
                published_at=tweet.get("created_at", ""),
                likes=metrics.get("like_count", 0),
                comments=metrics.get("reply_count", 0),
                shares=metrics.get("retweet_count", 0),
                tags=tags,
            ))

        logger.info(f"[Twitter] '{username}' 트윗: {len(posts)}개")
        return posts

    def get_post(self, post_id: str) -> Optional[Post]:
        if not self.bearer_token:
            return None
        url = f"https://api.twitter.com/2/tweets/{post_id}"
        params = {"tweet.fields": "created_at,public_metrics,entities,author_id"}
        resp = self._get(url, params=params, headers=self._auth_headers())
        if not resp:
            return None
        tweet = resp.json().get("data", {})
        metrics = tweet.get("public_metrics", {})
        return Post(
            platform=self.platform,
            post_id=post_id,
            url=f"https://twitter.com/i/web/status/{post_id}",
            content=tweet.get("text", ""),
            published_at=tweet.get("created_at", ""),
            likes=metrics.get("like_count", 0),
            comments=metrics.get("reply_count", 0),
            shares=metrics.get("retweet_count", 0),
        )
