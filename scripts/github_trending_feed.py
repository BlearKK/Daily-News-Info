"""生成「本周新星」RSS：近 7 天新建、按星数排序的仓库，供 Horizon 读取。
Horizon 的 OSS Insight 来源已在 2026-12-04 停用，这是最小的替代办法。"""
import json, os, sys, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
from xml.sax.saxutils import escape

out = sys.argv[1] if len(sys.argv) > 1 else "feed/github-trending.xml"
since = (datetime.now(timezone.utc) - timedelta(days=7)).strftime("%Y-%m-%d")
q = f"created:>{since} stars:>200"
url = ("https://api.github.com/search/repositories?q="
       + urllib.parse.quote(q) + "&sort=stars&order=desc&per_page=10")
req = urllib.request.Request(url, headers={
    "Accept": "application/vnd.github+json",
    "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
    "User-Agent": "horizon-trending-feed"})
repos = json.load(urllib.request.urlopen(req, timeout=30))["items"]

now = format_datetime(datetime.now(timezone.utc))   # 给每条打上“现在”的时间，避免被 24 小时窗口过滤掉
items = []
for r in repos:
    desc = (f"{r.get('description') or ''}\n\n语言：{r.get('language') or '未知'}；"
            f"Star：{r['stargazers_count']}；创建于 {r['created_at'][:10]}；"
            f"主题：{', '.join(r.get('topics') or [])}")
    items.append(f"<item><title>{escape(r['full_name'])}</title>"
                 f"<link>{escape(r['html_url'])}</link><guid>{escape(r['html_url'])}</guid>"
                 f"<pubDate>{now}</pubDate><description>{escape(desc)}</description></item>")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel>'
            "<title>GitHub 本周新星</title><link>https://github.com</link>"
            "<description>近 7 天新建、按星数排序</description>" + "".join(items) + "</channel></rss>")
print(f"wrote {len(items)} repos to {out}")
