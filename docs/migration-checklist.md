# Slowverb migration checklist

Audit date: 2 December 2026. Detail is in [audit.md](audit.md).

This checklist is for later. Nothing here has been done except the audit itself. Do not change DNS, do not cancel Squarespace, do not enable GitHub Pages, and do not publish to slowverb.com.au until Sam has reviewed a preview and said to launch.

## Phase 0 — Audit (this pull request)

- [x] Crawl nav, footer, and `sitemap.xml`, plus unlinked URLs.
- [x] Record titles, meta descriptions, headings, canonicals, structured data, Open Graph, and Twitter tags.
- [x] Record copy, packages, FAQ, and testimonials.
- [x] Record images with the resolutions Squarespace reports, and the two hosted videos.
- [x] Record both Formspree forms, fields, colours, and spam controls. No test submission sent.
- [x] Record redirects and public DNS. Nothing was changed.
- [x] Record third-party scripts and embeds.
- [x] Confirm the GitHub repo has no site code and Pages is off.

## Phase 1 — Decisions Sam still needs to make

- [ ] Confirm the repo should stay public or be made private. The GitHub API reports it **public**. A GitHub Pages site is public either way.
- [ ] Confirm `/new-page` (empty) and `/image-host` (two small logos) should keep their URLs.
- [ ] Confirm the three `imgg-demo` JPEGs (another Squarespace site, not visible in the testimonial carousel) can be archived rather than shown.
- [ ] Confirm both Formspree endpoints stay: enquiry `https://formspree.io/f/xnjneqog` and referral `https://formspree.io/f/mbdzkyyj`.
- [ ] Confirm which inbox receives each form, and that the Formspree plan can take the expected volume.
- [ ] Decide whether package prices stay off the site.
- [ ] Decide whether the live typos and the Loui / Louie / Louis spellings stay verbatim.
- [ ] Supply originals if any photo or video should be sharper than the CDN master (especially the 585×877 guitar photo and the 205×205 logos).
- [ ] Do not add Sydney or Central Coast claims unless Sam adds them himself. They are not on the site today.

## Phase 2 — Build (branch only, not live)

- [ ] Create a feature branch. Do not commit to `main` until review.
- [ ] Keep content out of the templates. Suggested layout:

```text
content/
  business.json        # name, duo, regions already claimed, social URLs
  navigation.json      # header vs footer targets, including / vs /home
  seo.json             # title, description, canonical, og image per path
  home.json
  packages.json        # both packages and the FAQ
  testimonials.json
  listen.json          # YouTube ids only
  contact.json         # enquiry fields
  referral.json
  thanks.json
  referral-thanks.json
media/
  originals/           # highest file Squarespace will serve, unmodified
  web/                 # resized derivatives used by the pages
src/
  templates/           # shared header, footer, page shells
  css/
  js/                  # form script and testimonial carousel only
scripts/
  build.py             # or a similarly small generator
dist/                  # generated HTML, gitignored or committed as the Pages output
```

- [ ] Generate one HTML file per public URL, including `/home`, `/thanks`, `/referral-thanks`, `/image-host`, and `/new-page`.
- [ ] Match the peach / terracotta / blue palette, Open Sans body, pill header, footer, and the form card (`#f7f3ea`, `#efede4`, `#2b1a12`).
- [ ] Load the display fonts the CSS names (Playfair Display, Inter, Cormorant Garamond) from files in the repo, or drop the names and use the families that actually load. Do not leave the look dependent on fonts installed on the visitor’s computer.
- [ ] Download Squarespace photos and both mp4s into `media/originals/`. Do not recompress those copies. Make web derivatives separately.
- [ ] Keep YouTube and Spotify as embeds. Do not rehost them.
- [ ] Do not link `/image-host` in the nav.
- [ ] Enquiry form: same fields, AJAX, both honeypots, 3-second timer, confirm-email checked and then removed, success goes to `/thanks`.
- [ ] Referral form: same behaviour, success goes to `/referral-thanks`, endpoint `mbdzkyyj`.
- [ ] No analytics tags, no new third-party scripts, no secrets.
- [ ] Add `sitemap.xml` and `robots.txt`. Canonical of `/home` stays `https://www.slowverb.com.au/`.
- [ ] Add a GitHub Actions workflow that *can* deploy to Pages later. Do not enable Pages in this phase. Do not add a CNAME file yet.
- [ ] Write a README: local preview, how to edit the content files, the form test plan, and the go-live steps for Sam.

## Phase 3 — Test before anyone sees it on the domain

- [ ] Preview locally on desktop and at 390px wide: home, packages, listen, contact, refer, both thank-you pages.
- [ ] Check heading text, package inclusions, FAQ answers, and testimonial wording against the live site.
- [ ] Check image crops against the live hero, packages blocks, and referral photos.
- [ ] Play both mp4s. Confirm the homepage video still reads as the band behind VIEW PACKAGES.
- [ ] Play all five YouTube Shorts and the Spotify embed.
- [ ] Keyboard-only: skip link, menu, FAQ accordion, form fields, buttons.
- [ ] Form test plan, done by Sam, not against production inboxes until he is ready:
  1. Open `/contact`, wait at least 3 seconds, fill every required field, mismatch the confirm email, and confirm the field blocks submit.
  2. Match the emails, submit, and confirm the browser lands on `/thanks` and the Spotify embed loads.
  3. Confirm the Formspree email arrived, the confirm-email value is absent, and `Form Type` is `Slowverb Enquiry`.
  4. Submit once with the honeypot filled and confirm it does not send.
  5. Repeat a happy-path submit on `/refer-a-couple` and confirm `/referral-thanks` and the referral inbox.
  6. On a phone width, confirm the form is one column and the button is reachable.
- [ ] Do not send a real couple’s details during the test. Use an address Sam controls.
- [ ] Compare titles, descriptions, and canonicals with section 2 of the audit.
- [ ] Validate the new `sitemap.xml` lists every URL that should keep working, including `/home`.

## Phase 4 — Staging, still off the real domain

- [ ] Sam reviews the branch.
- [ ] Only if Sam asks: enable GitHub Pages on the repo so `https://slowverb-music.github.io/slowverb-website/` (or the project URL GitHub assigns) serves the build. That URL is public. It does not touch slowverb.com.au.
- [ ] Leave Squarespace serving the real domain the whole time.
- [ ] Re-check the github.io copy on a phone and a laptop.
- [ ] Fix anything that drifted, on the branch.

## Phase 5 — Launch (Sam only, after sign-off)

Do these in order. The website change and the email DNS are separate. Do not delete the SPF or DMARC TXT records while changing the website records.

- [ ] Put a `CNAME` file in the site (`www.slowverb.com.au` or the apex, matching what GitHub Pages asks for) and push it.
- [ ] In the DNS console that currently uses `ns-cloud-c1`–`c4.googledomains.com`:
  - [ ] Leave TXT records (`v=spf1 -all` and the DMARC record) in place.
  - [ ] Remove the apex `A` records that point at Squarespace (`198.185.159.144`, `198.185.159.145`, `198.49.23.144`, `198.49.23.145`).
  - [ ] Add GitHub Pages apex `A` records: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`.
  - [ ] Optionally add GitHub Pages `AAAA` records: `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153`.
  - [ ] Change the `www` CNAME from `ext-sq.squarespace.com` to `slowverb-music.github.io`.
- [ ] In GitHub Pages settings, set the custom domain and wait until the certificate is issued. Enforce HTTPS.
- [ ] After DNS propagates, check `https://www.slowverb.com.au/` and `https://slowverb.com.au/` (apex should still reach the site, via GitHub’s apex records or a redirect).
- [ ] Check `/home`, `/packages`, `/listen`, `/contact`, `/refer-a-couple`, `/thanks`, `/referral-thanks`, `/image-host`, and `/new-page`.
- [ ] Submit one real test enquiry and one test referral. Confirm both inboxes.
- [ ] Only then, Sam unpublishes or passwords the Squarespace site. Until that moment `bat-coyote-mftl.squarespace.com` will keep serving the old site.
- [ ] Do not cancel the Squarespace subscription until the custom domain has been checked on the new host.
- [ ] Domain registration fees stay with the registrar. GitHub Pages hosting itself is free. Those are separate costs.

## URL map (keep these working)

| Live URL | New site | Notes |
| --- | --- | --- |
| `/` | Same page | Canonical home |
| `/home` | Same HTML as `/`, canonical still `/` | Footer already links here. Do not 404 it |
| `/packages`, `/listen`, `/contact` | Same paths | In the nav |
| `/thanks` | Same path | Enquiry form target. Not in the nav |
| `/refer-a-couple`, `/referral-thanks` | Redirect to `/` | Offer withdrawn 4 December 2026. Not in the nav or the sitemap |
| `/image-host` | Same path, not in the nav | Logos |
| `/new-page` | Same path, not in the nav | Empty unless Sam deletes it later |
| `/cart` | Do not rebuild commerce | Optional: a simple page that explains there is no shop, only if something still links to it |
| Apex and `http://` | Redirect to `https://www.slowverb.com.au` | GitHub Pages or DNS, at launch |

No path needs to change. No redirects are required for the public pages if those paths are all generated.
