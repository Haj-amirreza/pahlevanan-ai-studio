"""Read the Markdown tables locally. No dependencies or network."""
from pathlib import Path
from datetime import date
import argparse
import re

ROOT = Path(__file__).resolve().parent

def rows(name, pattern):
    for line in (ROOT / (name + '.md')).read_text(encoding='utf8').splitlines():
        if line.startswith('|'):
            r = [v.strip() for v in line.strip('|').split('|')]
            if re.fullmatch(pattern, r[0]):
                yield r

def check(condition, message):
    if not condition:
        raise SystemExit(message)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('query', nargs='?', default='stats',
                        help='stats, gaps, queue, videos, conflicts, S01E01 or title')
    parser.add_argument('--limit', type=int, default=5)
    parser.add_argument('--offset', type=int, default=0)
    args = parser.parse_args()
    check(args.offset >= 0 and args.limit > 0, 'invalid range')
    eps = list(rows('EPISODES_CATALOG', r'S\d\dE\d\d'))
    vids = list(rows('SOURCE_AND_LICENSES', r'Y\d+'))
    check(eps and all(len(r)==7 for r in eps), 'episode table error')
    check(all(len(r)==6 for r in vids), 'source table error')
    for v in vids:
        try:
            if date.fromisoformat(v[3]).isoformat() != v[3]:
                raise ValueError
        except ValueError:
            raise SystemExit('missing or invalid YouTube date '+v[0])
    check(len({r[0] for r in eps})==len(eps), 'duplicate episode')
    check(len({r[0] for r in vids})==len(vids), 'duplicate source')
    urls = [r[1].partition('](')[2].rstrip(')') for r in vids]
    check(len(set(urls))==len(urls), 'duplicate video URL')
    lookup = {r[0]:r for r in eps}
    for v,url in zip(vids,urls):
        check(url and v[2] in lookup and lookup[v[2]][6]==f'[{v[0]}]({url})',
              'source mismatch '+v[0])
    missing = [r for r in eps if r[6]=='—']
    check(len(vids)+len(missing)==len(eps), 'unmatched source')
    gaps = [r for r in eps if r[5]=='باز']
    conflicts = [r for r in eps if '—' not in r[2:4] and r[2]!=r[3]]
    for path in ROOT.glob('*.md'):
        for link in re.findall(r'\]\(([\w.-]+\.md)\)',path.read_text(encoding='utf8')):
            check((ROOT/link).is_file(), 'missing file '+link)
    if args.query=='queue':
        print('# صف داستان‌های باز')
        print()
        print('خروجی خودکار از دو جدول. پس از اصلاح، با python catalog.py queue بازسازی شود.')
        print('در بررسی فعلی رونوشت قابل خواندن برای این عنوان‌ها پیدا نشد و معرفی عمومی کانال جای داستان را نمی‌گیرد. اولویت با زیرنویس فارسی یا نسخهٔ مجاز هر قسمت است. برای شبدیز، مقایسه با صفار هم لازم است.')
        print()
        print('|شناسه|عنوان|زمان|ویدئو|خط قسمت|')
        print('|---|---|---|---|---|')
        source = (ROOT / 'EPISODES_CATALOG.md').read_text(encoding='utf8')
        positions = {line.split('|')[1]:i for i,line in enumerate(source.splitlines(),1) if line.startswith('|S0')}
        by_episode = {v[2]: v for v in vids}
        for r in gaps:
            duration = by_episode[r[0]][4].split('، ')[-1] if r[0] in by_episode else '؟'
            print(f'|{r[0]}|{r[1]}|{duration}|{r[6]}|{positions[r[0]]}|')
        return
    if args.query=='stats':
        print('episodes',len(eps),'plots',len(eps)-len(gaps),'gaps',len(gaps),
              'video_links',len(vids),'missing_video',len(missing),
              'youtube_dates',len(vids),'T_dates',sum(r[2]!='—' for r in eps),'T_W_conflicts',len(conflicts))
        return
    selected = {'gaps':gaps, 'videos':missing, 'conflicts':conflicts}.get(args.query)
    if selected is None:
        selected = [r for r in eps if args.query.upper()==r[0] or args.query in r[1]]
    print('matches',len(selected))
    for r in selected[args.offset:args.offset+args.limit]:
        if args.query in ('gaps','videos'):
            print(*r[:2])
        elif args.query=='conflicts':
            print(*r[:4])
        else:
            print(' | '.join(r))
            for v in vids:
                if v[2]==r[0]:
                    print(v[0],*v[3:])
if __name__=='__main__':
    main()
