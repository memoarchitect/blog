# MEMO Engineering Blog

Use Python 3.12 from the repository root. Zensical reads the staged Markdown under `.build/docs`. The build script creates it from the source in `docs`. Never edit the staged files.

## Write an article

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/new_post.py --title "Querying SysML v2 Models" --category "Model-Based Engineering" --tags "SysML v2,Model Querying"
python scripts/build.py --preview
python -m http.server 8000 --bind 127.0.0.1 --directory site
```

On Windows activate with `.venv\Scripts\Activate.ps1`. Open http://127.0.0.1:8000/ and rerun the preview build after edits. Preview includes drafts. Never upload its output. A public repository exposes the draft sources on GitHub even when the published site excludes them.

The command sets today’s date and creates a Markdown file under `docs/articles/posts` and an image directory under `docs/assets/images/<slug>`. Give `--category` again for a second discipline and use comma-separated tags from [the vocabulary](vocabulary.yml). Use Model-Based Engineering for model querying, documentation, visualization and automation. Add an author in `docs/articles/.authors.yml` before using a new `--author`.

## Review and release

1. Keep the original `slug` through title changes. It controls the permanent article URL, RSS identifier, image directory and Giscus discussion. Keep one H1 and a short introduction before `<!-- more -->`.
2. Replace all template guidance. Include a concrete example, its diagram, limitations and primary references. Link to the relevant product documentation. For additional resources use native Zensical `links` front matter. The build adds up to three related posts from overlapping tags or categories.
3. To record revisions use `date: {created: 2026-12-24, updated: 2026-12-25}`. Set `pin: true` for a featured article. Otherwise the latest article leads. Check the author, excerpt, navigation, table of contents and reading time.
4. Set `draft: false` only after editorial approval. Future dates stay out until a build on or after that date. Run `python scripts/build.py`, `python scripts/test_blog.py` and `python scripts/check_docs.py site blog`. The tests use a temporary folder for synthetic articles. The production build excludes drafts and their assets.
5. Open a pull request. After Pages is configured, a merge to main publishes the clean build under /blog/. Revert the merge and rerun the workflow to roll back. Preserve slugs when restoring articles.

The home page lists all eight disciplines and links to native category pages when articles exist. Empty disciplines get a short introduction instead. Zensical also builds tags, author profiles, yearly archives and pagination. The build script supplies an RSS feed. The eight initial drafts demonstrate the format and must stay unpublished.

## Comments

The community administrator must install Giscus, create Blog Discussions and supply the real category node ID in `project.extra.giscus_category_id` in `zensical.toml`. See the [community setup](https://github.com/memoarchitect/community/blob/main/ADMIN.md). An empty setting leaves a link to Discussions. Only articles receive comment containers. The integration uses exact search for `memo-blog/<slug>`, GitHub sign-in, lazy loading and theme messages scoped to giscus.app. Test both themes, navigation and a title change before enabling comments for readers. Clear the ID to disable loading without deleting discussions.
