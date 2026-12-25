// Set the real Blog Discussions ID after the community administrator creates it.
const categoryId = document.querySelector('meta[name="giscus-category"]')?.content;
function loadComments() {
  const host = document.querySelector('[data-discussion]');
  if (!host || !categoryId || host.dataset.initialized) return;
  host.dataset.initialized = 'true';
  const theme = () => document.body.dataset.mdColorScheme === 'slate' ? 'dark' : 'light';
  const script = document.createElement('script');
  script.src = 'https://giscus.app/client.js';
  script.crossOrigin = 'anonymous';
  script.async = true;
  Object.assign(script.dataset, {
    repo: 'memoarchitect/community', repoId: 'R_kgDOWgbbEw',
    category: 'Blog Discussions', categoryId, mapping: 'specific',
    term: 'memo-blog/' + host.dataset.discussion, strict: '1',
    reactionsEnabled: '1', emitMetadata: '0', inputPosition: 'top',
    theme: theme(), lang: 'en', loading: 'lazy'
  });
  host.append(script);
}
if (window.document$) window.document$.subscribe(loadComments);
else if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', loadComments);
else loadComments();
new MutationObserver(() => {
  const frame = document.querySelector('[data-discussion] iframe.giscus-frame');
  const theme = document.body.dataset.mdColorScheme === 'slate' ? 'dark' : 'light';
  frame?.contentWindow?.postMessage({giscus: {setConfig: {theme}}}, 'https://giscus.app');
}).observe(document.body, {attributes: true, attributeFilter: ['data-md-color-scheme']});
