#!/usr/bin/env python3
"""İşe Aldır — Saatlik Otomatik Kamu Haber & İlan Güncelleyici (v6.0)
GitHub Actions tarafından her saat başı (cron: '0 * * * *') çalıştırılır.
- Süresi dolan ilanları (deadline < bugün TRT) otomatik temizler.
- TRT Haber kamu/ekonomi ve Resmî Gazete RSS akışlarından güncel haberleri çeker.
- Mevcut sağlıklı data.json yapısını asla bozmadan günceller.
"""
import json
import os
import re
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

TRT = timezone(timedelta(hours=3))
DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data.json')
HEADERS = {'User-Agent': 'Mozilla/5.0 (compatible; IseAldirFeedBot/1.0)'}

RSS_FEEDS = [
    ('TRT Haber Ekonomi', 'https://www.trthaber.com/ekonomi_articles.rss', 'Kamu Haberleri'),
    ('TRT Haber Gündem', 'https://www.trthaber.com/gundem_articles.rss', 'Güncel'),
]

KEYWORDS = re.compile(
    r'(kpss|personel alım|işçi alım|memur|resm[iî] gazete|ösym|işkur|kariyer kapısı|atama|sözleşmeli)',
    re.IGNORECASE,
)


def fetch_rss_items(source_name, url, default_cat):
    items = []
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw = resp.read()
        root = ET.fromstring(raw)
        for item in root.findall('.//item')[:40]:
            title = (item.findtext('title') or '').strip()
            link = (item.findtext('link') or '').strip()
            desc = re.sub(r'<[^>]+>', '', (item.findtext('description') or '')).strip()
            if not title or not link:
                continue
            if not KEYWORDS.search(f'{title} {desc}'):
                continue
            now_tr = datetime.now(TRT)
            items.append({
                'id': f'rss-{abs(hash(link)) % 10**9}',
                'category': 'Resmî Gazete' if 'resm' in title.lower() else default_cat,
                'title': title[:160],
                'summary': (desc[:240] + '…') if len(desc) > 240 else desc,
                'source': source_name,
                'date': now_tr.strftime('%d.%m.%Y %H:%M'),
                'url': link,
            })
    except Exception as exc:
        print(f'[WARN] {source_name} okunamadı: {exc}')
    return items


def main():
    if not os.path.exists(DATA_PATH):
        print('[ERROR] data.json bulunamadı.')
        return

    with open(DATA_PATH, 'r', encoding='utf-8') as f:
        data = json.load(f)

    today_str = datetime.now(TRT).strftime('%Y-%m-%d')
    old_jobs = data.get('jobs', [])
    active_jobs = [j for j in old_jobs if j.get('deadline', '9999-12-31') >= today_str]
    removed_count = len(old_jobs) - len(active_jobs)

    existing_news = data.get('news', [])
    seen_urls = {n.get('url') for n in existing_news if n.get('url')}
    fresh = []
    for name, url, cat in RSS_FEEDS:
        for item in fetch_rss_items(name, url, cat):
            if item['url'] not in seen_urls:
                fresh.append(item)
                seen_urls.add(item['url'])

    merged_news = (fresh + existing_news)[:20]

    data['updatedAt'] = datetime.now(TRT).isoformat(timespec='seconds')
    data['jobs'] = active_jobs
    data['news'] = merged_news

    with open(DATA_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f'[OK] updatedAt={data["updatedAt"]} | aktif_ilan={len(active_jobs)} (silinen={removed_count}) | yeni_haber={len(fresh)}')


if __name__ == '__main__':
    main()
