"""Run integration checks in a disposable clone. Never publish test articles."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import sys
import subprocess
import xml.etree.ElementTree as ET
import yaml

root = Path(__file__).resolve().parents[1]
with TemporaryDirectory() as directory:
    copy = Path(directory) / 'blog'
    shutil.copytree(root, copy, ignore=shutil.ignore_patterns('.git', '.cache', '.venv', 'site', '.build'))
    def run(*args, ok=True):
        result = subprocess.run([sys.executable, *args], cwd=copy, capture_output=True, text=True)
        assert (result.returncode == 0) == ok, result.stdout + result.stderr
        return result.stdout.strip()

    args = ['scripts/new_post.py', '--title', 'Temporary compatibility probe', '--category',
            'Model-Based Engineering', '--category', 'Quality & Regulatory', '--tags', 'SysML v2,DDS']
    run(*args[:-1], 'unknown', ok=False)
    post = copy / run(*args)
    slug = 'temporary-compatibility-probe'
    asset = copy / 'docs/assets/images' / slug / 'private.svg'
    asset.write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
    run('scripts/build.py')
    site = copy / 'site'
    assert not (site / 'assets/images' / slug).exists()
    assert not any(slug in p.read_text() for p in site.rglob('*') if p.suffix in ('.html','.xml','.json'))
    assert 'data-discussion=' not in (site / 'index.html').read_text()
    _, source, _ = post.read_text().split('---\n', 2)
    meta = yaml.safe_load(source)
    assert meta['draft']
    meta.update(draft=False, date={'created': '2025-01-01', 'updated': '2025-02-01'})
    import datetime
    meta['date'] = {k:datetime.date.fromisoformat(v) for k,v in meta['date'].items()}
    def write(title):
        post.write_text('---\n'+yaml.safe_dump(meta)+'---\n# '+title+'\n\nTest.\n\n<!-- more -->\n\n## Detail\n\nA test.\n')
    write('Original heading')
    run('scripts/build.py')
    run('scripts/check_docs.py', 'site', 'blog')
    for category in ['model-based-engineering','quality--regulatory']:
        assert slug in (site / 'articles/category' / category / 'index.html').read_text()
    assert slug in (site / 'tags/index.html').read_text()
    assert any(slug in link.text for link in ET.parse(site / 'feed.xml').iterfind('channel/item/link'))
    page = site / 'articles' / slug / 'index.html'
    marker = f'data-discussion="{slug}"'
    assert marker in page.read_text()
    write('New heading')
    run('scripts/build.py')
    assert marker in page.read_text() and 'New heading' in page.read_text()
    meta['categories'] = ['Unknown']
    write('Invalid category')
    run('scripts/build.py', ok=False)
    print('Blog checks passed')
