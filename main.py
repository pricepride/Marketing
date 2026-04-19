#!/usr/bin/env python3
"""SNS 데이터 크롤러 CLI"""

import logging
import sys

import click
from rich.console import Console
from rich.table import Table
from rich import print as rprint

from crawlers import YouTubeCrawler, NaverBlogCrawler, TwitterCrawler, InstagramCrawler
from storage import DataStorage

console = Console()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)

CRAWLERS = {
    "youtube": YouTubeCrawler,
    "naver": NaverBlogCrawler,
    "twitter": TwitterCrawler,
    "instagram": InstagramCrawler,
}


@click.group()
def cli():
    """SNS 데이터 크롤러 - YouTube, Naver Blog, Twitter, Instagram"""


@cli.command("search")
@click.argument("keyword")
@click.option("-p", "--platform", default="all",
              type=click.Choice(["all", "youtube", "naver", "twitter", "instagram"]),
              help="크롤링할 플랫폼 (기본값: all)")
@click.option("-n", "--count", default=10, show_default=True, help="수집할 게시물 수")
@click.option("-f", "--format", "fmt", default="both",
              type=click.Choice(["json", "csv", "both"]), help="저장 형식")
@click.option("-o", "--output", default=None, help="저장 디렉토리 경로")
@click.option("--no-save", is_flag=True, help="파일 저장 없이 결과만 출력")
def search(keyword, platform, count, fmt, output, no_save):
    """키워드로 SNS 데이터 검색 및 수집"""
    storage = DataStorage(output) if output else DataStorage()

    platforms = list(CRAWLERS.keys()) if platform == "all" else [platform]

    for plat in platforms:
        console.rule(f"[bold cyan]{plat.upper()} 크롤링: '{keyword}'")
        crawler = CRAWLERS[plat]()

        with console.status(f"[bold green]{plat} 데이터 수집 중..."):
            if plat == "instagram":
                posts = crawler.search(keyword, count)
                if not posts:
                    console.print(f"[yellow]Instagram: 비즈니스 계정 API 필요. get_my_media() 사용을 권장합니다.[/yellow]")
                    continue
            else:
                posts = crawler.search(keyword, count)

        if not posts:
            console.print(f"[yellow]결과 없음 (API 키를 확인하세요)[/yellow]")
            continue

        _print_table(posts, plat)

        if not no_save:
            saved = storage.save(posts, plat, keyword, fmt)
            for ext, path in saved.items():
                console.print(f"[green]저장됨:[/green] {path}")

        console.print(f"[bold]총 {len(posts)}개 수집 완료[/bold]\n")


@cli.command("youtube-channel")
@click.argument("channel_id")
@click.option("-n", "--count", default=10, show_default=True, help="수집할 동영상 수")
@click.option("-f", "--format", "fmt", default="both", type=click.Choice(["json", "csv", "both"]))
@click.option("-o", "--output", default=None)
def youtube_channel(channel_id, count, fmt, output):
    """YouTube 채널의 최신 동영상 수집"""
    storage = DataStorage(output) if output else DataStorage()
    crawler = YouTubeCrawler()

    console.rule(f"[bold cyan]YouTube 채널: {channel_id}")
    with console.status("[bold green]동영상 목록 수집 중..."):
        posts = crawler.get_channel_videos(channel_id, count)

    if not posts:
        console.print("[yellow]결과 없음 (API 키 및 채널 ID를 확인하세요)[/yellow]")
        return

    _print_table(posts, "youtube")
    saved = storage.save(posts, "youtube_channel", channel_id, fmt)
    for ext, path in saved.items():
        console.print(f"[green]저장됨:[/green] {path}")
    console.print(f"[bold]총 {len(posts)}개 수집 완료[/bold]")


@cli.command("naver-news")
@click.argument("keyword")
@click.option("-n", "--count", default=10, show_default=True)
@click.option("-f", "--format", "fmt", default="both", type=click.Choice(["json", "csv", "both"]))
@click.option("-o", "--output", default=None)
def naver_news(keyword, count, fmt, output):
    """네이버 뉴스 검색"""
    storage = DataStorage(output) if output else DataStorage()
    crawler = NaverBlogCrawler()

    console.rule(f"[bold cyan]Naver 뉴스: '{keyword}'")
    with console.status("[bold green]뉴스 수집 중..."):
        posts = crawler.search_news(keyword, count)

    if not posts:
        console.print("[yellow]결과 없음 (API 키를 확인하세요)[/yellow]")
        return

    _print_table(posts, "naver_news")
    saved = storage.save(posts, "naver_news", keyword, fmt)
    for ext, path in saved.items():
        console.print(f"[green]저장됨:[/green] {path}")
    console.print(f"[bold]총 {len(posts)}개 수집 완료[/bold]")


@cli.command("twitter-user")
@click.argument("username")
@click.option("-n", "--count", default=10, show_default=True)
@click.option("-f", "--format", "fmt", default="both", type=click.Choice(["json", "csv", "both"]))
@click.option("-o", "--output", default=None)
def twitter_user(username, count, fmt, output):
    """특정 Twitter 유저의 최근 트윗 수집"""
    storage = DataStorage(output) if output else DataStorage()
    crawler = TwitterCrawler()

    console.rule(f"[bold cyan]Twitter @{username}")
    with console.status("[bold green]트윗 수집 중..."):
        posts = crawler.get_user_tweets(username, count)

    if not posts:
        console.print("[yellow]결과 없음 (Bearer Token을 확인하세요)[/yellow]")
        return

    _print_table(posts, "twitter")
    saved = storage.save(posts, "twitter_user", username, fmt)
    for ext, path in saved.items():
        console.print(f"[green]저장됨:[/green] {path}")
    console.print(f"[bold]총 {len(posts)}개 수집 완료[/bold]")


@cli.command("instagram-me")
@click.option("-n", "--count", default=10, show_default=True)
@click.option("-f", "--format", "fmt", default="both", type=click.Choice(["json", "csv", "both"]))
@click.option("-o", "--output", default=None)
def instagram_me(count, fmt, output):
    """내 Instagram 계정 미디어 수집"""
    storage = DataStorage(output) if output else DataStorage()
    crawler = InstagramCrawler()

    console.rule("[bold cyan]Instagram 내 미디어")
    with console.status("[bold green]미디어 수집 중..."):
        posts = crawler.get_my_media(count)

    if not posts:
        console.print("[yellow]결과 없음 (Access Token을 확인하세요)[/yellow]")
        return

    _print_table(posts, "instagram")
    saved = storage.save(posts, "instagram_me", "my_media", fmt)
    for ext, path in saved.items():
        console.print(f"[green]저장됨:[/green] {path}")
    console.print(f"[bold]총 {len(posts)}개 수집 완료[/bold]")


@cli.command("list")
@click.option("-p", "--platform", default=None, help="특정 플랫폼 필터")
def list_files(platform):
    """저장된 크롤링 결과 파일 목록"""
    storage = DataStorage()
    files = storage.list_files(platform)
    if not files:
        console.print("[yellow]저장된 파일이 없습니다.[/yellow]")
        return
    table = Table(title="저장된 크롤링 결과", show_lines=True)
    table.add_column("파일명", style="cyan")
    for f in files:
        table.add_row(f)
    console.print(table)


def _print_table(posts, platform: str):
    table = Table(title=f"{platform.upper()} 결과 ({len(posts)}개)", show_lines=True, max_width=120)
    table.add_column("제목/내용", style="white", max_width=50, no_wrap=False)
    table.add_column("작성자", style="cyan", max_width=20)
    table.add_column("좋아요", justify="right", style="green")
    table.add_column("조회수", justify="right", style="blue")
    table.add_column("날짜", style="yellow", max_width=20)

    for p in posts:
        title = (p.title or p.content or "")[:80]
        if len(title) > 60:
            title = title[:57] + "..."
        table.add_row(
            title,
            str(p.author or ""),
            f"{p.likes:,}",
            f"{p.views:,}",
            str(p.published_at or "")[:10],
        )
    console.print(table)


if __name__ == "__main__":
    cli()
