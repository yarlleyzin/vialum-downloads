# Vialum website

Static site published with GitHub Pages from `docs/` (branch `main`, folder `/docs`).

- Source: `site/template.html`, `site/strings.json` (en + pt-BR), `site/style.css`, `site/app.js`.
- Build: `python site/build.py <privacy-masked-screens-dir> <brand-assets-dir> [version]` → `docs/`.
- No frameworks, external fonts or trackers. The latest release and its files come from the GitHub Releases API (cached for 1 h in `localStorage`, 6 s timeout); on failure every download button falls back to the releases page.
- Local preview: `python -m http.server 8765 --directory docs`.

Copyright (C) 2026 Yarlley Lucas. All rights reserved.