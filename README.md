# Personal website

Static site, no framework. The live page is `index.html` in the timeline style
(dark, gold accents, one dated column, after Andrej Karpathy's page). The framing is
optimization first, with epidemiology as an application.

## Edit

1. Change facts in `styles/content.py` (bio, news, papers, roles, service).
2. Run `python styles/build_styles.py`. It rewrites `index.html` and the four
   candidate styles in `styles/`.

Never hand-edit `index.html`, because the next build overwrites it.

Paper figures live in `assets/thumbs/` and were cropped from each paper's PDF or FIG folder.

## Other styles

`styles/index.html` switches between the four candidates (A Classic after Jon Barron,
B Editorial, C Showcase, D Timeline). `styles/previews/` holds full-page screenshots.

## Preview locally

Launch config `website` in `D:\work\phd\.claude\launch.json` serves this folder on
http://localhost:8767 (style picker at /styles/).

## Publish on GitHub Pages

1. Create a public repo named `Mordecai2001.github.io`.
2. Push the contents of this folder to its `main` branch.
3. The site goes live at https://mordecai2001.github.io/

`.nojekyll` tells Pages to serve the files as they are.

## Sources

Every paper was checked on 2026-11-03: CIKM, KDD, CCWC and SNTA against Crossref,
ViperQ against the arXiv API, MITA against Google Scholar (it has no DOI).
