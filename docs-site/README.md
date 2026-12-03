# docs-site: the site notes as a static website

`tools/build_site_pages.py` turns `sites/*.md` into a small static HTML site in `docs-site/build/`: an index page plus one page per site note. No dependencies, nothing tracked in git except this README.

**Status: prepared, not live.** GitHub Pages only makes sense once the repository is public. Until then the generator and the workflow exist so the flip is one step:

1. Make the repository public.
2. In the repo settings, enable GitHub Pages with "GitHub Actions" as the source.
3. In `.github/workflows/pages.yml`, add the `push` trigger (it is commented out) so the site rebuilds on every push, or run it manually from the Actions tab.
