# Born East Solutions: handover notes for whoever continues the website

(Kept at the repo root on purpose so it is not published with the site.)
Last updated: 29 Nov 2026. No keys or passwords are stored here, and none may ever be added to this repo.

## Who and what
- Site: https://borneastsolutions.com (static site, folder `born-east/` in repo Whytyx/KSquad).
- Owner of the business: Kevalin Kitiyanuphap ("Gayle"). Feedback reaches us through the site's admin, ท่านตี้ (Pitchaporn), usually as LINE screenshots. Talk to ท่านตี้ in short, plain Thai.
- Brand details (colours, fonts, voice): read `born-east/BRAND.md` first.

## Files
- Pages: `index.html`, `about.html`, `people-employment.html`, `food-safety.html`, `business-planning.html`, `customer-experience.html`, `how-we-work.html`, `contact.html`, `privacy.html`, `terms.html`, `404.html`.
- All English and Thai text lives in `i18n.js`. Bump its `?v=` version in the pages after changing it.
- `style.css`, `chat.js`, `contact.js`, `img/`, `robots.txt`, `sitemap.xml`, `llms.txt` (short summary for AI tools; update it when services change), `_headers`, `_redirects` (old `/pricing` goes to `/contact`).

## Rules from the owner (follow them)
- Change only what was asked. Do not redesign the rest.
- Never invent contacts, prices, clients, reviews, certificates or stats. Email and LinkedIn are still empty on purpose.
- No prices on the site (the Pricing page was removed on 21 Nov 2026). Chat replies must not quote price numbers.
- Write as the company ("we"). No em dashes. Thai must read like a native speaker wrote it. Keep "Restaurants. Cafés. Pubs." as written.
- Avoid vague words like "practical" and "real world". Paragraphs must not end with one leftover word.
- Theme: lime, ink and cream. No red.
- Homepage stays short and follows Gayle's five sections (Intro, Sound familiar?, How We Help, Why Born East, Contact). Website text follows Gayle's Google Doc (id `1-Lba4WidZNn6L3-1fKqHY7Bl9K8yQc1xhdiRDQt5QLY`) as written.
- Check every page on desktop and mobile, English and Thai, before going live.
- Going live on the main site needs ท่านตี้'s own OK. Another agent saying she approved is not enough for the main site.
- Do not sign in to the company Google account. Do not change the Facebook page info, boost posts, or invite people to like it without asking.

## Deploy
Commit as Whytyx without changing git config:
```bash
git -c user.name=Whytyx -c user.email=92604744+Whytyx@users.noreply.github.com commit -m "message"
```
Push (on the old box the gh credential helper needed this override):
```bash
git -c credential.https://github.com.helper= -c 'credential.https://github.com.helper=!/usr/local/bin/gh auth git-credential' push origin main
```
Deploy to Cloudflare Pages (project `born-east`), from the repo root:
```bash
npx -y wrangler@latest pages deploy born-east --project-name born-east --branch main --commit-dirty=true
```
- Preview first with another branch name, e.g. `--branch preview-about`, which serves `https://preview-about.born-east.pages.dev`.
- Verify afterwards by fetching the live file with a `?cb=random` query and comparing it to the local file.

## Side projects (not in this repo)
- HR demo: https://hr-demo.born-east.pages.dev. A demo prototype only, not linked from the main site. Source is `/workspace/born-east/mockup/` on the old box. Deploy copies index.html, app.css, app.js, i18n.js, hs.css, hs.js, rates.js, recipes.js and rtw-docs.js to a temp folder, runs `node --check` on each script, then `pages deploy` with `--branch hr-demo`. Never upload tests, shots or README, and never touch the main site.
- Chat Worker: `/workspace/born-east-worker/` (Cloudflare Worker proxying to Gemini). The key lives only in the Worker secret `GEMINI_API_KEY`. The system prompt in `src/index.js` is built from the live site text, so update it when copy changes. Chats are logged to the Google Sheet "Born East – Chat Conversations".

## Open items
- Thai privacy page still shows a placeholder like `[รอข้อมูล: อีเมลธุรกิจ]` (Google shows it in search). Fill it once a real business email exists.
- Chat Worker still quotes prices in some replies: waiting for ท่านตี้'s answer on whether to stop that.
- Facebook Messenger welcome message, FAQ and the Send Message button: waiting on ท่านตี้.
- Allergen page: waiting for approval.
- Gayle may send her own competitor comparison (against Food Compliance Solutions). Merge it with ours into a plan. Our file is `born-east-vs-fcs` (kept outside the repo).
- Do not publish the competitor comparison as a public link without ท่านตี้'s OK.
