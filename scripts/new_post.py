"""Create an unpublished article from a controlled vocabulary."""
import argparse
import datetime as dt
import re
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
VOCAB = yaml.safe_load((ROOT / 'vocabulary.yml').read_text())
AUTHORS = yaml.safe_load((ROOT / 'docs/articles/.authors.yml').read_text())['authors']


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument('--title', required=True)
    cli.add_argument('--category', action='append', choices=VOCAB['categories'], required=True)
    cli.add_argument('--tags', required=True)
    cli.add_argument('--author', choices=AUTHORS, default='somesh')
    args = cli.parse_args()
    tags = list(dict.fromkeys(t.strip() for t in args.tags.split(',')))
    unknown = set(tags) - set(VOCAB['tags'])
    if unknown:
        cli.error(f'Unknown tags {sorted(unknown)}')
    slug = re.sub('[^a-z0-9]+', '-', args.title.lower()).strip('-')
    if not slug or '\n' in args.title:
        cli.error('Use a single-line title with letters or numbers')
    today = dt.date.today()
    meta = dict(date=today, slug=slug, authors=[args.author],
                categories=list(dict.fromkeys(args.category)), tags=tags, draft=True)
    directory = ROOT / 'docs/articles/posts'
    if any(directory.glob(f'*-{slug}.md')):
        cli.error('An article with this slug already exists')
    post = directory / f'{today}-{slug}.md'
    body = (ROOT / 'templates/article-template.md').read_text().format(title=args.title)
    with post.open('x', encoding='utf-8') as f:
        f.write('---\n' + yaml.safe_dump(meta, sort_keys=False) + '---\n\n' + body)
    (ROOT / 'docs/assets/images' / slug).mkdir(exist_ok=True, parents=True)
    print(post.relative_to(ROOT))


if __name__ == '__main__':
    main()
