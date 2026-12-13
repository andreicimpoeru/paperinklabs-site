# paperinklabs.com

Static site for paperink labs, served by GitHub Pages at https://paperinklabs.com.

- `index.html`, `privacy.html`: pages (privacy is linked from store listings, keep the URL stable).
- `style.css`: tokens and components, same rules as the INK Sort style guide: grays on the 16-level e-ink grid, hard ink-block shadows, no motion.
- `theme.js`: light/dark (follows the device, toggle remembered per browser).
- `logo.svg`, `favicon.svg`: the mark. `logo-options.html`: the options it was picked from.
- `fonts/PlaypenSans.woff2`: Latin subset of Playpen Sans (SIL OFL, `fonts/OFL.txt`), self-hosted so the site loads nothing from third parties.
- `CNAME`: custom domain for GitHub Pages.

Preview locally: `python3 -m http.server` and open http://localhost:8000.
