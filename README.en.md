# zaur.cn

English | [简体中文](README.md)

Zaurak's personal homepage. A pure static single-page site built with Vue 3 and vanilla CSS, with no build step.

Adapted from [quietseek/home](https://github.com/quietseek/home) (MIT): Vue and Remix Icon are both loaded locally (no CDN dependency), the Education section has been restored, contact details now open in a copyable popover, and all other copy has been rewritten.

> This is the English translation of [README.md](README.md), based on the original Chinese text by [Zaurak-ai](https://github.com/Zaurak-ai). If the two versions differ, the Chinese version is authoritative.

## Local preview

```bash
npm run dev      # starts at http://localhost:3000
```

You can also use `python3 -m http.server 3000`; this is just a static directory.

## Editing content

**All content lives in `index.html`** and is split into two parts:

1. The title / description / OG tags in `<head>` — for SEO and share cards
2. The configuration object in the `<script>` block at the bottom — all on-page copy

| Configuration object | What it controls |
| --- | --- |
| `site` | Site name and tagline |
| `navLinks` | Top navigation (English; labels match the corresponding section headings exactly: `About Me` / `Education` / `Skills` / `Research` / `Connect`) |
| `profile` | Avatar, name, one-line role, and bio |
| `socialLinks` | Social links (icon names from [Remix Icon](https://remixicon.com/); **rerun the subset script after adding icons**) |
| `about` | About Me copy and cards |
| `experience` | Education timeline (`major` / `gpa` render as badges; GPA is shown only here) |
| `skills` | Skill groups ordered "Build → Detect → Platform → Compute", with index numbers, positioning copy, and skill tags (`items` is an array of strings; no quantitative ratings) |
| `projects` | Project cards |
| `stats` | Statistics (not duplicated in Education; the visitor count is a date-based pseudo-count, explained below). The section sits between `How Discovery Happens` and `Resources` |
| `resourceLinks` | Resource cards at the bottom |
| `quotes` | The five English quotes in the "How Discovery Happens" section (original English + author), placed before Resources and rotated every 8 seconds |

Refresh after editing; no build is required.

**When adding or removing icons** (adding or removing `ri-xxx` classes in `index.html`), you must rerun the subset script; otherwise new icons will not render, or unused glyphs will remain:

```bash
python3 _assets/subset_icons.py     # requires fonttools + brotli
```

It scans the icon classes used in `index.html`, extracts the matching glyphs from the full set in `_assets/remixicon-src/`, and regenerates `static/css/remixicon.css` and `static/fonts/remixicon.woff2|woff` (about 8 KB total). The full 453 KB version is kept only as a local source; the page never loads it.

Other files that need manual maintenance:

| File / location | Purpose | When to update |
| --- | --- | --- |
| `static/img/og-image.png` | 1200×630 share card | Regenerate when the avatar or tagline changes |
| `static/img/favicon.png` | 64×64 tab icon | When the avatar changes |
| `sitemap.xml` / `robots.txt` | Search indexing | When adding pages |
| `static/img/bimi-logo.svg` | BIMI logo (SVG Tiny PS, 256×256, vectorized from the avatar) | Regenerate when the avatar changes; **it must remain publicly readable**, because the BIMI record `default._bimi` points to it |
| `47385860c99e919998eb9048d164da5a.txt` | WeChat site-owner verification (domain ownership) | **Do not delete it or add it to the `_redirects` block list**: WeChat may re-check periodically; if the file disappears, verification is lost and link risk warnings may return |
| `404.html` | Custom 404 page | **Do not delete it**: if Pages does not find `404.html` at the root, it treats the project as an SPA and returns the homepage with a 200 status for every missing path (soft 404 / duplicate content) |
| Footer `Updated 2026.11` | Last updated date | After every content change |
| JSON-LD in `index.html` | Person structured data | When the institution or research direction changes |
| `font-family` in `static/css/index.css` | System font stack | If switching to embedded fonts (check the license and file size) |
| The `index.css?v=` query in `index.html` | CSS cache busting | **Increment it every time `index.css` changes**, otherwise visitors may keep using old styles |
| `VISITOR_EPOCH_DAY` in `index.html` | Start date for the pseudo visitor counter | Change it to reset the count or move the start date (the count is 0 on the day you change it) |
| `_headers` | Cloudflare Pages security headers (CSP / X-Frame-Options / Permissions-Policy / COOP / CORP + `*.pages.dev` noindex) | Only effective on Pages, not in local preview; **run a meta CSP pre-check before changing CSP** |
| `_redirects` | 301s `/_assets/*` and platform configuration back to the homepage | When adding root-level files you do not want public |
| Cloudflare dashboard → Security → Settings → **Email Address Obfuscation** | Must remain **off** | If enabled, it rewrites `mailto:` in `.no-js-fallback` to `[email protected]` placeholders, reintroduces `email-decode.min.js`, and users with JavaScript disabled cannot see the contact details; the main page email is already plain text in the inline script, so turning it off does not reduce security |

The avatar is `static/img/avatar.png` (512×512, white background removed). To change it, put the source image at `_assets/avatar-src.jpg` and run `python3 _assets/make_avatar.py`; it will trim the white edges and generate a transparent PNG.

Items in `socialLinks` with `popup` (primary email, backup email, WeChat) do **not** navigate directly when clicked. Instead, they open a small text box showing the address or ID: click "Copy" to write it to the clipboard; email entries also offer a "Compose email" (mailto) action. Clicking outside, pressing Esc, scrolling, or resizing the window closes the popover. External links without `popup` (GitHub) still navigate directly.

To change the email or WeChat ID, edit the corresponding `popup.value` and `popup.mailto` in `socialLinks`.

## Privacy rules (public homepage — must be followed)

This repository is deployed as a publicly accessible site. The display name is always the pseudonym `Zaurak`; the real name is not shown. When updating content, **do not** put the following in `index.html`:

- Real name, gender, age, political affiliation, place of origin / current residence, ID number, phone number, home address, or personal email
- Language test scores, individual course grades, and credits (GPA is shown via the `gpa` field in `experience`; do not list individual course grades)
- Names of supervisors and lab members, lab room numbers, WeChat Official Account posts, or other information that could be used to identify the person (**exception**: the site owner has explicitly authorized keeping the student role "class monitor and deputy secretary of the Youth League branch" in `experience`; do not remove it)
- Specific mechanisms, experimental workflows, construct/cell-line names, patent numbers, yield figures, or model metrics from unpublished projects
- Redundant details unrelated to personal identity, such as volunteer hours

Allowed: school and college, degree and dates, public honors and scholarships, journal/year/author position of published papers (without full titles), a **one-sentence summary** of research interests, and skill categories.

Each research card in `projects` stays to one sentence and contains no experimental details; `skills` lists skill names as tags, with no levels or percentages.

## Deploying to Cloudflare Pages

The repository is `Zaurak-ai/mypage` (public). After pushing your local changes:

1. Cloudflare dashboard → **Workers & Pages** → **Create application** → **Pages** → **Connect to Git**
2. Select GitHub and authorize. This installs the **Cloudflare Pages GitHub App** (unrelated to WorkBuddy); under repository access choose *Only select repositories* → `Zaurak-ai/mypage`, then **Install & Authorize** → **Begin setup**. Both public and private repositories are supported.
3. Select the repository and fill in the build settings:

   | Field | Value | Notes |
   | --- | --- | --- |
   | Project name | Any name (`mypage` works) | Only affects the temporary `<project>-xxx.pages.dev` domain, not the final `zaur.cn` |
   | Production branch | `main` | |
   | Framework preset | **None** | Choosing Vue would run `npm run build`, which this project does not have |
   | Build command | **Leave blank** | No build step. The official Git integration docs explicitly allow this; if the deploy log reports a build failure, come back and enter `exit 0` (another official equivalent) |
   | Build output directory | **Leave blank** | The UI already shows a fixed `/` prefix; leaving the field blank means the repository root. **Do not enter `/` manually**, or it becomes `//`. In the old UI with a plain input, either `/` or blank means the root |
   | Root directory (advanced) / Environment variables (advanced) | Keep collapsed; leave blank | |

   Although the repository has `package.json`, it has no build script and no lockfile, so dependency installation is not triggered; with the build command blank, Cloudflare uploads the root directory contents directly.

   > ⚠️ Pointing the output directory at the repository root means **the entire repository root is uploaded as the site root**; `README.md`, `LICENSE`, `NOTICE`, `package.json`, and `_assets/` all become public URLs (for example, `zaur.cn/README.md`). The repository currently contains no sensitive information, but do not put private files in the repository root in the future.

4. **Save and Deploy** — after about a minute you will get a `<project>.pages.dev` temporary URL. **Open it first and confirm the site works**, then bind the domain.
5. Open the project → **Custom domains** → **Set up a domain** → enter `zaur.cn` → Continue.

   `zaur.cn` is already a zone in the same Cloudflare account (its NS records point to Cloudflare). Cloudflare will automatically create the CNAME record (CNAME flattening for the apex) and issue a certificate; **you do not need to add records manually**.

   > ⚠️ Do not manually add a CNAME to `*.pages.dev` in DNS first — the official docs state that adding the record before associating the domain in Pages causes a **522 error**. Also, if `zaur.cn` already has old A/CNAME records, delete them in DNS Records before binding.

   Certificate issuance may take a few minutes; use **Full (strict)** SSL/TLS mode. Flexible can cause redirect loops.

After that, each `git push` goes live in about 30 seconds. To use `www` as well, add `www.zaur.cn` and create a 301 redirect from `www` to the apex under Cloudflare **Rules → Redirect Rules**.

## Notes

- **Vue version**: `static/js/vue.global.prod.js` is Vue **3.5.45** (global production build, released 2026-11-05), committed manually. `package.json` has no `vue` dependency and no lockfile, so it **will not upgrade automatically**. To upgrade, download `https://unpkg.com/vue@<version>/dist/vue.global.prod.js`, replace the file, and update the version in `THIRD-PARTY-LICENSES.md`.
- **Zero external requests**: Third-party services such as Hitokoto, Today's Poetry, and Busuanzi have been removed. The quotes are five local English quotes in `quotes` (selected by the site owner: Albert Szent-Györgyi, Albert Einstein ×2, Niels Bohr, Richard Feynman). The section title is `How Discovery Happens`; quotes rotate every 8 seconds, and the page shows only the English original and author — no translation or source line. **The visitor count is a pseudo-count**: it starts from `VISITOR_EPOCH_DAY` (2026-11-05, day 0) and increments by 1 for each calendar day in Beijing time; every visitor sees the same value. It is computed purely with `Date.now()`, uses no localStorage, makes no requests, and collects no real visit data. It recalculates every minute in `onMounted`, so it updates automatically if the page stays open across midnight. To change the start date, edit `Date.UTC(2026, 10, 5)` in `index.html` (months are zero-based).
- **Icon font subsetting**: only the 25 glyphs actually used in `index.html` are kept; CSS drops from 120 KB to 1.7 KB, and the font from 333 KB to about 6 KB. Everything loads locally; no jsDelivr requests. The full source is in `_assets/remixicon-src/`; see above for regeneration.
- **Font strategy**: body text uses a system font stack (PingFang SC on macOS / Microsoft YaHei on Windows / Source Han Sans on Linux), with zero downloads and no licensing risk; a few spots such as the brand name and index numbers keep a monospace font. No Chinese font files are embedded — HarmonyOS Sans, for example, is free for commercial use, but its license prohibits modification, and at 4 MB it would negate the performance optimization, so it is not used.
- **Progressive enhancement and graceful degradation**: `#app` has `v-cloak`, and an inline `[v-cloak]{display:none}` in `<head>` hides the uncompiled template until Vue mounts, preventing a flash of raw `{{ }}` values. During that time a minimal `.boot-screen` (brand name) is shown and removed by the script after mount. The Vue file is preloaded with `<link rel="preload">` to shorten the wait. Entry animations are enabled only if `<head>` detects `IntersectionObserver` and the user has not requested reduced motion (`.motion-ready`). If JavaScript is disabled, the Vue file fails to load, or initialization throws, the page hides `#app`, removes the loading placeholder, and shows the static intro and contact details in `.no-js-fallback`.
- **Accessibility**: decorative icons are marked `aria-hidden`; social icons have `aria-label`; English quotes are marked `lang="en"`; the copy button uses `aria-live="polite"`; external links use `rel="noopener noreferrer"`. The `.skip-link` lets keyboard users jump directly to `#main-content`; the contact popover closes on Escape, returns focus to the trigger, and traps Tab inside the `role="dialog"` (focus trap). `prefers-reduced-motion` is supported (particles, typewriter effect, and quote rotation are skipped). On narrow screens, navigation wraps into a compact layout instead of being hidden.
- **Sharing, search, and print**: `og:image` is a dedicated 1200×630 image; `favicon` is 64×64; OG and `twitter:title/description/image` tags are complete (X can fall back to OG, but explicit tags are safer); `index.html` includes Person structured data; `sitemap.xml` / `robots.txt` support search indexing. Anchor jumps use `scroll-margin-top` so headings are not hidden by the fixed nav. `@media print` switches to black on white, hides particles and navigation, fixes the title to `Zaurak`, and appends contact details and external URLs.
- **Indexing policy**: only Google / Bing should index the site; Chinese search engines should not. The live `robots.txt` is a **concatenation of two sections**: Cloudflare injects a managed "# BEGIN/END Cloudflare Managed Content" section at the top (`Content-Signal: search=yes,ai-train=no` and `Disallow: /` for AI crawlers such as `Baiduspider` / `PetalBot` / `Bytespider` / `GPTBot`), and the repository's `robots.txt` is appended verbatim after it to cover Chinese crawlers missing from the managed section, such as `Sogou` / `360Spider` / `YisouSpider` / `Sosospider` / `ToutiaoSpider`. `Googlebot` / `Bingbot` / social preview crawlers are not listed separately; they fall through to the final `User-agent: * / Allow: /`. **Do not change the wildcard group to `Disallow: /`** (that would also block Google, Bing, and share-card previews), and do not delete the local file (Chinese crawlers would be allowed again). Note that `robots.txt` only prevents crawling; if a page is already indexed, use a UA-specific `X-Robots-Tag: noindex` header to remove it — use one or the other, not both, for the same crawler. The root `404.html` also serves an SEO purpose: without it, Pages treats the project as an SPA and returns the homepage with a 200 status for any missing path, creating soft 404s and duplicate content; with it, the site returns a proper 404, and the page itself carries `noindex, nofollow`. Site navigation is all `#anchors`, with no client-side routing, so it is unaffected.
- **Security headers and access control**: the root `_headers` file is parsed by Cloudflare Pages (the file itself is not public) and sets CSP, `X-Frame-Options: DENY`, `Permissions-Policy`, COOP / CORP, and `X-Robots-Tag: noindex` for `*.pages.dev`. CSP must keep `'unsafe-inline'` (the page has 2 inline `<script>` and 2 inline `<style>` blocks) and `'unsafe-eval'` (Vue's global build includes the runtime template compiler and calls `new Function`); **removing either will blank the entire page**, so test any policy change locally with an equivalent `<meta http-equiv="Content-Security-Policy">` first. The CSP benefits are mainly in `default-src` / `connect-src` / `frame-ancestors` / `object-src` / `base-uri` / `form-action`; XSS protection relies on the site having no user input. `_redirects` 301s development-only assets and platform configuration back to the homepage; `LICENSE` / `NOTICE` / `THIRD-PARTY-LICENSES.md` / `README.md` / `sitemap.xml` / `robots.txt` remain public (required for compliance and search indexing). **These two files only take effect on Cloudflare Pages**; local `python3 -m http.server` does not parse them.
- **Performance**: on mobile, the particle count is halved and `shadowBlur` is disabled; desktop appearance is unchanged. With `prefers-reduced-motion`, all animations remain off.
- The site has no ICP filing and uses Cloudflare's overseas nodes, so access speed from mainland China may fluctuate.

## License

This project is licensed under the [Apache License 2.0](LICENSE); copyright and attribution notices are in [NOTICE](NOTICE).

The page skeleton is based on [quietseek/home](https://github.com/quietseek/home) (MIT). MIT allows relicensing but requires keeping the original copyright notice and license text, so the full text is retained in [THIRD-PARTY-LICENSES.md](THIRD-PARTY-LICENSES.md). Remix Icon v3.5.0 is also Apache-2.0, consistent with the project's main license.
