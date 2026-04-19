import json
import os
import csv
from datetime import datetime
from typing import List

import pandas as pd

import config
from models import Post


class DataStorage:
    def __init__(self, output_dir: str = None):
        self.output_dir = output_dir or config.OUTPUT_DIR
        os.makedirs(self.output_dir, exist_ok=True)

    def _filename(self, platform: str, keyword: str, ext: str) -> str:
        safe_keyword = keyword.replace(" ", "_").replace("#", "").replace("/", "_")[:30]
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return os.path.join(self.output_dir, f"{platform}_{safe_keyword}_{timestamp}.{ext}")

    def save_json(self, posts: List[Post], platform: str, keyword: str) -> str:
        path = self._filename(platform, keyword, "json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump([p.to_dict() for p in posts], f, ensure_ascii=False, indent=2)
        return path

    def save_csv(self, posts: List[Post], platform: str, keyword: str) -> str:
        if not posts:
            return ""
        path = self._filename(platform, keyword, "csv")
        df = pd.DataFrame([p.to_dict() for p in posts])
        # 리스트 컬럼을 문자열로 변환
        for col in ["tags", "images", "extra"]:
            if col in df.columns:
                df[col] = df[col].apply(lambda x: json.dumps(x, ensure_ascii=False) if isinstance(x, (list, dict)) else x)
        df.to_csv(path, index=False, encoding="utf-8-sig")
        return path

    def save(self, posts: List[Post], platform: str, keyword: str, fmt: str = "both") -> dict:
        """fmt: 'json' | 'csv' | 'both'"""
        result = {}
        if fmt in ("json", "both"):
            result["json"] = self.save_json(posts, platform, keyword)
        if fmt in ("csv", "both"):
            result["csv"] = self.save_csv(posts, platform, keyword)
        return result

    def load_json(self, path: str) -> List[dict]:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def list_files(self, platform: str = None) -> List[str]:
        files = []
        for f in sorted(os.listdir(self.output_dir), reverse=True):
            if platform and not f.startswith(platform):
                continue
            files.append(os.path.join(self.output_dir, f))
        return files
