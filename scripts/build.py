"""Validate the sources and assemble the editorial pages before Zensical runs."""
from datetime import date, datetime, time, timezone
from email.utils import format_datetime
from html import escape
from pathlib import Path
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import yaml
from new_post import AUTHORS, ROOT, VOCAB

BASE = 'https://memoarchitect.com/blog/'
DOCS = ROOT / '.build/docs'
CATEGORIES = VOCAB['categories']


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_article(path):
    parts = path.read_text(encoding='utf-8').split('---\n', 2)
    require(len(parts) == 3 and not parts[0], 'Missing YAML front matter')
    meta, body = yaml.safe_load(parts[1]), parts[2].strip()
    require(isinstance(meta, dict), 'Metadata must be an object')
    for field, choices in [('authors', AUTHORS), ('categories', CATEGORIES), ('tags', VOCAB['tags'])]:
        values = meta.get(field)
        require(isinstance(values, list) and values and len(set(values)) == len(values)
                and set(values) <= set(choices), f'Invalid {field} {values}')
    slug = meta.get('slug', '')
    require(re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', slug) and slug not in
            ('category', 'archive', 'author', 'page', 'posts'), 'Invalid permanent slug')
    dates = meta.get('date')
    created = dates.get('created') if isinstance(dates, dict) else dates
    updated = dates.get('updated', created) if isinstance(dates, dict) else created
    require(type(created) is date and type(updated) is date and updated >= created, 'Invalid dates')
    for key in ['draft', 'pin']:
        require(type(meta.get(key, False)) is bool, f'{key} must be a boolean')
    require(body.startswith('# ') and '<!-- more -->' in body, 'Missing title or excerpt')
    require(not meta.get('article_id'), 'The build assigns the discussion identifier')
    if not meta.get('draft'):
        require('Describe the engineering question and why it matters.' not in body,
                'Replace the article template before publishing')
    return dict(meta=meta, slug=slug, date=created, title=body.splitlines()[0][2:],
                body=body, path=path, url=f'articles/{slug}/')


def link(post):
    return f'<a href="{post["url"]}">{escape(post["title"])}</a>'


def article_list(posts):
    return ''.join(f'<li>{link(p)}</li>' for p in posts)


def index(posts):
    lines = ['---\nhide: [navigation, toc]\n---\n# MEMO Engineering Blog', 'Engineering decisions behind medical devices, from clinical work to software, hardware and assurance.']
    if posts:
        feature = next((p for p in posts if p['meta'].get('pin')), posts[0])
        lines += ['## Featured article', link(feature)]
    lines += ['## Browse by engineering discipline', '<div class="disciplines">']
    for name, details in CATEGORIES.items():
        entries = [p for p in posts if name in p['meta']['categories']]
        slug = name.lower().replace('&', '').replace(' ', '-')
        count = len(entries)
        url = f'articles/category/{slug}/'
        if not count:
            empty = DOCS / url / 'index.md'
            empty.parent.mkdir(parents=True, exist_ok=True)
            empty.write_text(f'# {name}\n\n{details["description"]}\n\nNo articles published yet. [Browse other disciplines](../../../index.md).\n')
        label = escape(name)
        icon = details['icon']
        lines.append(f'<section><span class="discipline-icon" aria-hidden="true">{icon}</span><h3><a href="{url}">{label}</a></h3>'
                     f'<p>{escape(details["description"])}</p><ul>{article_list(entries[:3])}</ul>'
                     f'<a href="{url}">View all · {count} article{"s" if count != 1 else ""}</a></section>')
    lines += ['</div>', '## Recent articles', '<ul>'+article_list(posts[:6])+'</ul>' if posts else
              'No articles have been published yet. Subscribe to receive the first issue.',
              '[All articles](articles/index.md) · [Tags](tags.md) · [Archive](archive.md) · [Authors](authors.md) · [RSS feed](feed.xml)']
    (DOCS / 'index.md').write_text('\n\n'.join(lines), encoding='utf-8')
    years = sorted({p['date'].year for p in posts}, reverse=True)
    for page, title, links in [
        ('archive', 'Article archive', [f'- [{y}](articles/archive/{y}/)' for y in years]),
        ('authors', 'Authors', [f'- [{a["name"]}](articles/author/{k}/)' for k, a in AUTHORS.items()
                                 if any(k in p['meta']['authors'] for p in posts)])]:
        (DOCS / f'{page}.md').write_text('# '+title+'\n\n'+('\n'.join(links) or 'No published articles yet.')+'\n')


def write_article(post, posts):
    meta = dict(post['meta'], article_id=post['slug'])
    related = [p for p in posts if p != post and any(set(meta[k]) & set(p['meta'][k]) for k in ('tags', 'categories'))]
    footer = ['[Permanent link]('+BASE+post['url']+') · [MEMO documentation](https://memoarchitect.com/memo/)']
    if related:
        footer += ['## Related articles', *[f'- [{p["title"]}]({BASE}{p["url"]})' for p in related[:3]]]
    text = '---\n'+yaml.safe_dump(meta, sort_keys=False)+'---\n\n'+post['body']+'\n\n'+'\n'.join(footer)+'\n'
    dest = DOCS / post['path'].relative_to(ROOT / 'docs')
    dest.write_text(text, encoding='utf-8')


def feed(posts):
    rss = ET.Element('rss', version='2.0')
    channel = ET.SubElement(rss, 'channel')
    for field, value in [('title', 'MEMO Engineering Blog'), ('link', BASE), ('description', 'Medical device engineering')]:
        ET.SubElement(channel, field).text = value
    for post in posts:
        item = ET.SubElement(channel, 'item')
        ET.SubElement(item, 'title').text = post['title']
        for key in ('link', 'guid'):
            ET.SubElement(item, key).text = BASE + post['url']
        ET.SubElement(item, 'pubDate').text = format_datetime(datetime.combine(post['date'], time(), timezone.utc))
    ET.ElementTree(rss).write(DOCS / 'feed.xml', encoding='utf-8', xml_declaration=True)


def main():
    posts, seen = [], set()
    for path in sorted((ROOT / 'docs/articles/posts').rglob('*.md')):
        try:
            post = read_article(path)
            require(post['slug'] not in seen, 'Duplicate slug')
        except (ValueError, yaml.YAMLError) as e:
            raise SystemExit(f'{path}: {e}') from e
        seen.add(post['slug'])
        if (not post['meta'].get('draft') and post['date'] <= date.today()) or '--preview' in sys.argv:
            posts.append(post)
    posts.sort(key=lambda p: p['date'], reverse=True)
    if DOCS.exists():
        shutil.rmtree(DOCS)
    shutil.copytree(ROOT / 'docs', DOCS, ignore=shutil.ignore_patterns('posts', 'images'))
    (DOCS / 'articles/posts').mkdir()
    for post in posts:
        if '--preview' in sys.argv:
            post['meta']['draft'] = False
        write_article(post, posts)
        images = Path('assets/images') / post['slug']
        if (ROOT / 'docs' / images).exists():
            shutil.copytree(ROOT / 'docs' / images, DOCS / images)
    index(posts)
    feed(posts)
    subprocess.run([sys.executable, '-m', 'zensical', 'build', '--clean', '--strict'], cwd=ROOT, check=True)
    require((ROOT / 'site/sitemap.xml').exists(), 'Missing sitemap')
    for post in posts:
        result = ROOT / 'site' / post['url'] / 'index.html'
        require(result.exists() and 'data-discussion=' in result.read_text(), f'Check article {post["slug"]}')


if __name__ == '__main__':
    main()
