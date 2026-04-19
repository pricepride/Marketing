# SNS 데이터 크롤러

YouTube, Naver Blog/News, Twitter, Instagram 데이터를 수집하는 마케팅 크롤링 도구입니다.

## 지원 플랫폼

| 플랫폼 | 필요 자격증명 | 기능 |
|--------|-------------|------|
| YouTube | YouTube Data API v3 | 키워드 검색, 채널 동영상 수집 |
| Naver Blog | Naver Search API | 블로그/뉴스 검색 |
| Twitter | Bearer Token (API v2) | 키워드 검색, 유저 트윗 수집 |
| Instagram | Access Token | 해시태그 검색, 내 미디어 조회 |

## 설치

```bash
pip install -r requirements.txt
```

## 환경 설정

```bash
cp .env.example .env
# .env 파일에 API 키 입력
```

## 사용법

### 키워드 검색 (전체 플랫폼)
```bash
python main.py search "마케팅" --count 20
```

### 특정 플랫폼만 검색
```bash
python main.py search "K-pop" --platform youtube --count 10
python main.py search "맛집" --platform naver --count 30
python main.py search "트렌드" --platform twitter --count 20
```

### YouTube 채널 수집
```bash
python main.py youtube-channel UCxxxxxx --count 20
```

### Naver 뉴스 검색
```bash
python main.py naver-news "인공지능" --count 15
```

### Twitter 유저 트윗 수집
```bash
python main.py twitter-user elonmusk --count 20
```

### Instagram 내 미디어 수집
```bash
python main.py instagram-me --count 30
```

### 저장된 파일 목록 확인
```bash
python main.py list
python main.py list --platform youtube
```

## 출력 형식

- JSON: 구조화된 전체 데이터
- CSV: 엑셀에서 바로 열 수 있는 형식
- 기본값: JSON + CSV 모두 저장 (`--format both`)

저장 경로: `./output/` (`.env`의 `OUTPUT_DIR`로 변경 가능)
