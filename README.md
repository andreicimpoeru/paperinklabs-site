# paperinklabs.com

Static site for paperink labs, served by GitHub Pages at https://paperinklabs.com.

- `index.html`, `privacy.html`, `games/ink-sort/` (INK Sort info page: how to play, levels, e-ink, FAQ; uses `../../` paths): pages (privacy is linked from store listings, keep the URL stable).
- `games/ink-solitaire/`: the same for INK Solitaire.
- `games/ink-maze/`: the same for INK Maze, the kids' game, which has its own "For kids" section on the home page.
- `style.css`: tokens and components, same rules as the INK Sort style guide: grays on the 16-level e-ink grid, hard ink-block shadows, no motion.
- `theme.js`: dark by default, light/dark toggle remembered per browser.
- `logo.svg` (light), `logo-dark.svg`, `favicon.svg`: the "paper[ink] labs" wordmark as outlines, built by `tools/make_logo.py`. `logo-options.html`: the options it was picked from (F).
- `fonts/PlaypenSans.woff2`: Latin subset of Playpen Sans (SIL OFL, `fonts/OFL.txt`), self-hosted so the site loads nothing from third parties.
- `ink-sort/`: the INK Sort web build (Godot, single-threaded, so no special headers needed). Generated, never edit by hand: run `tools/export_web.sh ../paperinklabs-site` in the ink-sort repo. Godot needs HTTPS (or localhost) to start.
- `ink-maze/`: the INK Maze web build, made the same way from the ink-maze repo. It has no Umami script on purpose: the site promises that the kids' game collects nothing. It keeps its settings in a browser database of its own (see its `web/shell.html`), because Godot games on one domain otherwise share one and can overwrite each other's saves. Do the same for any new game.
- `ink-solitaire/`: the INK Solitaire web build, made the same way from the ink-solitaire repo. It has the Umami script, like INK Sort, and its own browser database, like INK Maze.
- `CNAME`: custom domain for GitHub Pages.
- SEO: every page has a description, canonical URL and Open Graph/Twitter tags; `index.html` carries JSON-LD (Organization, WebSite, VideoGame). `robots.txt` points to `sitemap.xml`: add new pages there and bump `lastmod`. `404.html` uses absolute paths so it works at any depth. `logo-options.html` is `noindex`.
- `images/social-*.png`: 1200x630 link-preview cards, rendered from `tools/social/*.html` by `tools/make_social.sh` (headless Chrome). The play pages' tags live in each game repo's `web/shell.html`.

Preview locally: `python3 -m http.server` and open http://localhost:8000 (use localhost, not a LAN IP, or the game refuses to start without HTTPS).
