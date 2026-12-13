# paperinklabs.com

Static site for paperink labs, served by GitHub Pages at https://paperinklabs.com.

- `index.html`, `privacy.html`: pages (privacy is linked from store listings, keep the URL stable).
- `style.css`: tokens and components, same rules as the INK Sort style guide: grays on the 16-level e-ink grid, hard ink-block shadows, no motion.
- `theme.js`: dark by default, light/dark toggle remembered per browser.
- `logo.svg` (light), `logo-dark.svg`, `favicon.svg`: the "paper[ink] labs" wordmark as outlines, built by `tools/make_logo.py`. `logo-options.html`: the options it was picked from (F).
- `fonts/PlaypenSans.woff2`: Latin subset of Playpen Sans (SIL OFL, `fonts/OFL.txt`), self-hosted so the site loads nothing from third parties.
- `ink-sort/`: the INK Sort web build (Godot, single-threaded, so no special headers needed). Generated, never edit by hand: run `tools/export_web.sh ../paperinklabs-site` in the ink-sort repo. Godot needs HTTPS (or localhost) to start.
- `CNAME`: custom domain for GitHub Pages.

Preview locally: `python3 -m http.server` and open http://localhost:8000 (use localhost, not a LAN IP, or the game refuses to start without HTTPS).
