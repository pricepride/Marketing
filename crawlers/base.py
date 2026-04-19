import time
import logging
from abc import ABC, abstractmethod
from typing import List, Optional

import requests

import config
from models import Post

logger = logging.getLogger(__name__)


class BaseCrawler(ABC):
    platform: str = ""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(config.HEADERS)
        self.delay = config.REQUEST_DELAY
        self.max_retries = config.MAX_RETRIES

    def _get(self, url: str, params: Optional[dict] = None, headers: Optional[dict] = None) -> Optional[requests.Response]:
        for attempt in range(self.max_retries):
            try:
                resp = self.session.get(url, params=params, headers=headers, timeout=10)
                resp.raise_for_status()
                time.sleep(self.delay)
                return resp
            except requests.RequestException as e:
                logger.warning(f"[{self.platform}] 요청 실패 (시도 {attempt+1}/{self.max_retries}): {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(self.delay * (attempt + 1))
        return None

    @abstractmethod
    def search(self, keyword: str, count: int = 10) -> List[Post]:
        """키워드로 게시물 검색"""

    @abstractmethod
    def get_post(self, post_id: str) -> Optional[Post]:
        """개별 게시물 상세 조회"""
