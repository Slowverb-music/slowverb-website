# Slowverb website audit

Audit date: 2 December 2026.

Source: the public site at <https://www.slowverb.com.au/> (Squarespace 7.1). Original Squarespace host: `bat-coyote-mftl.squarespace.com`. Website id `695aff05febeac1c5ae0258d`. Time zone on the site: Australia/Sydney. Language: en-AU.

This is an audit only. No site was built. DNS, Squarespace, GitHub Pages, and the live domain were not changed. No form was submitted. No credentials were collected.

Update, 4 December 2026: the static site no longer publishes the Refer a Couple offer. `/refer-a-couple` and `/referral-thanks` redirect to `/`. The inventory below still describes the Squarespace site as it was on the audit date. Squarespace itself was not edited.

The GitHub repo `Slowverb-music/slowverb-website` was empty apart from a one-line README (`# slowverb-website`) on `main` (commit `4ed3de1`, "Initial commit"). No earlier feature branch exists. GitHub Pages is not enabled.

## 1. What the site is

Slowverb is a wedding and events duo (Sam and Loui) based in the Hunter Valley, NSW. The public site presents them as a refined duo that covers ceremony, canapés, dinner, cocktail hour, reception, and DJ, with custom packages. The visual system is warm and spare: a peach page, a terracotta accent, a muted blue, large photography, and a lot of whitespace. It does not look like a stock wedding template in layout, but three images in the homepage source are template-demo files (see assets).

There is no public price list for the packages. The only dollar amounts on the site are a $100 fee per extra requested song and a $100 referral dinner. There is no published email address or phone number.

The name is spelled three ways in the copy: Loui, Louie, and Louis. Sam is spelled consistently.

## 2. Pages

Crawled from the header, footer, `sitemap.xml`, and direct requests. Header **Home** points at `/`. Footer **HOME** and the footer wordmark point at `/home`. Both URLs serve the same page.

| URL | HTTP | Title | Meta description | Purpose | Nav |
| --- | --- | --- | --- | --- | --- |
| `/` | 200 | Slowverb Wedding Duo \| Acoustic, Band & DJ – Hunter Valley NSW | Slowverb is a refined Hunter Valley wedding duo offering acoustic, duo band and DJ entertainment in one seamless package. From ceremony to last dance, Slowverb creates beautifully paced, unforgettable musical moments for weddings and private events. | Homepage: hero photo, intro, background video, testimonial carousel | Header Home |
| `/home` | 200, same content as `/` | Same title and description as `/`. Canonical is `https://www.slowverb.com.au` | Same | Duplicate homepage. This is the URL in `sitemap.xml` | Footer Home and footer wordmark |
| `/packages` | 200 | Wedding Music Packages \| Acoustic, Duo & DJ - Slowverb \| Wedding Music – SLOWVERB | Explore Slowverb’s wedding music packages, from intimate ceremony and golden hour acoustic sets to full-day soundtracked celebrations with live duo and DJ. Thoughtfully curated entertainment designed to suit the flow, atmosphere and priorities of your wedding. | Two packages, musical-style copy, photos, a short DJ video, FAQ accordion | Header and footer |
| `/listen` | 200 | Listen to Slowverb \| Wedding Duo, Acoustic & DJ Music \| Wedding Music – SLOWVERB | Listen to Slowverb’s wedding music and live duo performances. Watch curated acoustic, duo and DJ-style videos to experience the sound, atmosphere and energy Slowverb brings to ceremonies, cocktail hours and wedding receptions. | Five YouTube Shorts | Header and footer |
| `/contact` | 200 | Contact Slowverb \| Wedding Music Enquiries & Bookings \| Wedding Music – SLOWVERB | Get in touch with Slowverb to enquire about wedding music and event entertainment. Share your date, location and vision, and connect with a refined acoustic duo offering ceremony, cocktail hour and reception music across the Hunter Valley and NSW. | Enquiry form | Header and footer |
| `/refer-a-couple` | 200 | Refer a Couple \| Wedding Music – SLOWVERB | None | $100 dinner referral offer, Pavilion Kitchen photos, referral form | Header and footer |
| `/thanks` | 200 | Thank You \| Slowverb Wedding Music Enquiry \| Wedding Music – SLOWVERB | Thanks for reaching out to Slowverb. Your wedding music enquiry has been received and we’ll be in touch shortly. In the meantime, listen to Slowverb’s curated selections and get a feel for the sound. | Success page for the enquiry form, plus Spotify and social icons | Hidden. Form redirects here |
| `/referral-thanks` | 200 | Same title and description as `/thanks` | Same text as `/thanks`, which talks about an enquiry rather than a referral | Success page for the referral form | Hidden. Referral form redirects here |
| `/image-host` | 200 | Image host \| Wedding Music – SLOWVERB | None | Two 205×205 logo files on an otherwise empty page | Not in nav. Listed in the sitemap |
| `/new-page` | 200 | New Page \| Wedding Music – SLOWVERB | None | Empty. Header, peach background, and footer only | Not in nav. Listed in the sitemap |
| `/cart` | 200 | SLOWVERB | Not captured as a custom description | Empty Squarespace cart | Not in the visible nav. A `/cart` link exists in the page markup |
| `/search` | 403 | — | — | Squarespace search is blocked | Not linked |
| `/account` | Redirects to `/?userAccountPath=&authenticationPath=%2Flogin&noredirect=` | — | — | Squarespace customer-account login | Not in the visible nav |
| `/config` | Redirects to Squarespace login | — | — | Admin. Not a public page | Not linked |
| Any unknown path, e.g. `/about` | 404 | SLOWVERB | — | Default missing page inside the site chrome | — |

Checked and **not** public pages: `/about`, `/gallery`, `/faq`, `/enquiry`, `/enquiries`, `/weddings`, `/events`, `/music`, `/blog`, `/privacy`, `/privacy-policy`, `/terms`, `/sitemap` (the human page; `sitemap.xml` exists). FAQ content lives on `/packages`, not on its own URL.

`/listen/` and `/packages/` also return 200. Squarespace is serving the slashed and unslashed URLs as the same page rather than redirecting one to the other.

### Homepage structure (desktop, 1440px)

Measured section heights:

1. Header, about 90px. Peach bar. White pill links: HOME, PACKAGES, LISTEN, CONTACT, with REFER A COUPLE wrapped onto a second row. An English language control sits on the right. The site title in the header is hidden. There is a skip-to-content link.
2. Hero, about 1304px. Full-bleed photo `Homepage image.png` (the duo against a blue sky; the words SLOW VERB are in the photograph). Overlay heading, H2: "ACOUSTIC, DUO & DJ ENTERTAINMENT IN ONE PLACE".
3. Intro, about 769px, peach. Display lines "MEMORIES FOR A LIFETIME" (italic serif) and "SOUNDTRACKED" (heavy sans), then two paragraphs and an outline LISTEN button to `/listen`.
4. Video band, about 1089px. Native background video `Landing Page.mp4`. A white VIEW PACKAGES button links to `/packages`. The frame visible at audit was a black-and-white reception.
5. Testimonials, about 450px, white. One quote at a time, previous/next controls, five slides.
6. Footer, about 368px, peach, three columns: wordmark SLOWVERB (this is the page’s only H1, and it links to `/home`), a vertical nav, and "Memories for a lifetime / SOUNDTRACKED".

On a 390px-wide screen the pills collapse to a hamburger. The hero crops in on the two figures, and the H2 sits over the lower part of the photo.

### Packages structure

Peach page. A very large orange PACKAGES title (the source text is `PAckages`; CSS uppercases it). Two intro paragraphs. Then alternating blocks:

- Musical Style: photo plus blue text panel.
- The Golden Hour Package: photo plus the offer.
- The Full Soundtrack: photo plus the offer.
- A short DJ video (`Services - DJing.mp4`).
- An FAQ accordion.
- The shared footer.

The mobile page is one long column (about 8200px tall at 390px wide).

### Listen

Large orange LISTEN, then "LISTEN TO SLOWVERB", then five vertical YouTube Shorts stacked in a narrow column (custom CSS forces a 9:16 frame, max width about 420px, rounded corners).

### Contact

Large orange CONTACT, then a blue stacked line "THE MUSIC / SOUNDS / BETTER / WITH YOU", then the enquiry card. On desktop the card is centred, max-width 740px. First name / last name share a row, and phone / town share a row. Under 640px those rows become one column.

### Refer a couple

Headline "KNOW A COUPLE GETTING MARRIED? ENJOY DINNER ON US". Subcopy offers a $100 dinner at a local Newcastle spot if the couple books and pays a deposit. A "How it works" band uses Pavilion Kitchen photography. The partner line says "This month we are stoked to be partnering with The Pavilion Kitchen" and links to `https://www.instagram.com/thepavkitchen`. That sentence will go stale. The referral form sits below.

### Thank-you pages

`/thanks`: "Thanks so much for reaching out. We’ll be in touch shortly 🤍", four social icons (Instagram, Facebook, TikTok, YouTube), and a Spotify embed of the playlist **SLOWVERB SELECTS**.

`/referral-thanks`: "Thanks so much for the referral. We’ve received it and will be in touch if they book with us 🤍" plus a line about the dinner reward, and the same Spotify embed. Its title and meta description are copied from the enquiry thank-you page.

Social icons were visible on `/thanks`. They were not visible in the desktop homepage header or footer. The four profiles are saved on the site:

- Instagram: <https://www.instagram.com/slowverb.sounds/>
- Facebook: <https://www.facebook.com/profile.php?id=61584806340933>
- TikTok: <https://www.tiktok.com/@slowverb.sounds>
- YouTube: <https://www.youtube.com/@slowverb.sounds>

## 3. Copy to preserve

Homepage intro, in full:

> Slowverb is a refined and versatile wedding duo creating unforgettable musical moments from “I do” to the last dance. With hundreds of performances across weddings and private events, Slowverb brings a calm confidence and musical intuition that allows each celebration to feel effortless, personal, and perfectly paced. Based in the Hunter Valley, the duo is trusted for their ability to read the room and shape the atmosphere, whether that means intimate acoustic ceremony music, laid-back cocktail vibes, or an energetic reception that keeps guests on their feet.

> You need Slowverb for your Ceremony, Canapes, Dinner, Cocktail party or Reception. Intentional music, delivered with restraint, flow, and feeling.

Packages intro:

> After years of performing at high-energy wedding receptions and corporate events, Slowverb has refined its focus toward more intimate, thoughtfully curated performances. Slowverb provides an acoustic vocal soloist for ceremonies, duo for canapés and dinner, with the option to seamlessly transition into DJ sets later in the night.

> Every Slowverb booking is approached with care and intention, with packages tailored to suit the unique flow, atmosphere, and priorities of each wedding.

Musical Style mentions a vineyard at golden hour and compares the feeling to Khruangbin or Leon Bridges.

### Packages (no public prices)

**The Golden Hour Package.** Ceremony through golden-hour cocktails.

- Acoustic solo: ceremony, including 30 minutes of live music before the ceremony, and up to 3 songs during it.
- Duo: 2 × 45 minute sets with a 15 minute break.
- Includes: setup before guests arrive; audio, performance lighting, rugs, leads, and mics (battery-powered gear available); live aisle, signing, and processional songs, including up to 3 songs learned if needed; moving between ceremony and canapés; break and formality music; a meeting with Sam and Louis.

**The Full Soundtrack.** The all-day package.

- The same acoustic solo.
- Duo: up to 4 × 45 minute sets with 15 minute breaks, times and places adjustable (the page’s example is 2 sets at cocktail hour and 2 at dinner).
- Dancefloor DJ: 2 hours after the reception.
- Includes everything in Golden Hour, plus a microphone for speeches.

The source says "isle", "signing", and "Louis". Those are the live words.

### FAQ (on `/packages`)

- **Travel.** Free for Newcastle and Hunter Valley events. Outside that, they will quote. Destination weddings are welcome.
- **Changes and customisation.** They will tailor a package.
- **Songs not on the setlist.** The set list is curated. They do not take requests during the show. Ceremony, first dance, and similar moments can be learned with at least four weeks’ notice, at $100 per track.
- **Meet beforehand.** Yes, in person locally or on Zoom, with Loui and Sam.
- **Equipment.** Speakers, leads, power, microphones, and lighting, described as covering 10 to 200 guests. Brands named: Bose, Yamaha, Pioneer.
- **See them live.** Monthly gigs in Newcastle.
- **Space.** Roughly 3 m × 3 m.
- **Bitcoin.** Yes, on-chain, on the Bitcoin network.

### Testimonials (homepage carousel)

1. Rory & Brad. Wedding. "absolutely fantastic… Highly recommended!"
2. Gwill & Maddie. Country wedding. Cocktail hour, then a dancefloor. "Sam and Loui".
3. Jess & Hayden. "Sam and Louie".
4. Tyler & Jess. Loui solo guitar at the ceremony, then both at the lawn party. Calls them "some of Newcastle’s best musicians".
5. Hannah, Wilson Asset Management. Company offsite. Not a wedding.

Quotes are stored as headings (H2) in the Squarespace list. The full sentences are on the live page and should be copied verbatim in the build, including the mismatched spellings of Loui.

### What the site does not say

No page claims Central Coast or Sydney as a service area. The only "Sydney" strings in the homepage HTML are the time zone `Australia/Sydney`. Hunter Valley and Newcastle are the places named in the copy. A later build should not add location claims that are not already on the site.

`bookings.slowverb@gmail.com` was named in the project brief. It does not appear on the public site. The string `user@domain.com` in the HTML is a Squarespace placeholder, not a contact address.

## 4. Assets

Resolutions below are the `originalSize` / `data-image-dimensions` values in the page, which are the uploaded dimensions Squarespace reports. CDN delivery also offers smaller widths. File sizes of the original masters were not all downloaded; where a derivative was fetched, that size is noted as a derivative, not the master.

### Photographs and graphics on the Slowverb library

| File | Original pixels | Where it appears | Alt text | Notes |
| --- | --- | --- | --- | --- |
| `Homepage image.png` | 3674×2449 | Homepage hero. Also the social/OG image for every page | Empty | PNG. A 1500px-wide derivative was about 487 KB. Variants listed: 100w, 300w, 500w, 750w, 1000w, 1500w, 2500w, plus the 3674px original. High-res exists on the CDN. The wordmark is part of the photo. |
| `Guitar and synth jam` | 585×877 | Packages | "Slowverb wedding duo performing live, featuring electric guitar and synth in an intimate, atmospheric setting." | This is the full upload. No larger variant exists. Soft for a full-width photo. |
| `Gwill wedding tree pic.JPG` | 1365×2048 | Packages | "Slowverb wedding duo performing live acoustic music outdoors beneath a tree, featuring guitar and electronic percussion." | Portrait. |
| `2148-0026-3.JPG` | 2818×4185 | Packages | "Slowverb wedding duo performing live with electric guitar and electronic percussion in an intimate indoor setting." | Largest photo on the site. |
| `Benny_Pavilion_Cafe_1.JPG` | 3261×4076 | Refer a couple | Empty | Pavilion Kitchen. |
| `the-pav-kitchen-…-1920px-w-144ppi.PNG` | 1920×1540 | Refer a couple | Empty | Partner logo. Filename says 1920px wide. |
| `pavilion-by-slingtown-…-55.jpg` | 2000×1331 | Refer a couple, used twice | Empty | Venue interior. |
| `Invoice logo copy.png` | 205×205 | `/image-host` only | Empty | Small square logo. No larger version is referenced. |
| `slowverb-signature.png` | 205×205 | `/image-host` only | Empty | Small signature mark. No larger version is referenced. |
| Favicon, light | Served at 100×100 | Site icon, light scheme | — | `favicon.ico` URL, file is a PNG. Original upload size above 100px was not confirmed. |
| Favicon, dark | Served at 100×100 | Site icon, dark scheme | — | Separate asset from the light icon. Same caveat. |

### Images in the homepage source that do not show

Three JPEGs are in the homepage HTML and in `sitemap.xml`, on a **different** Squarespace site id (`5ec321c2af33de48734cc929`), and the filenames start with `imgg-demo`:

- `imgg-demo-nLRbokBp.jpg` — 1280×896
- `imgg-demo-dr4UJ5bT.jpg` — 1280×896
- `imgg-demo-nD6Pzw4T.jpg` — 1280×896

They sit in the data for the testimonial list. The rendered carousel has five text slides and no background image (`background-image: none`). These look like Squarespace template sample images, not Slowverb uploads. They were not visible on the desktop homepage at audit. Keep them in an archive until Sam says to drop them. Do not treat them as brand photography.

### Video (Squarespace video CDN)

Both files include AAC audio. The highest HLS rendition matches `originalSize`, so a higher master was not exposed. The pre-transcode upload is not available as a separate public URL. HLS playlists are signed and expire; do not store those signed URLs.

| File | Pixels | Duration | Codecs | Where |
| --- | --- | --- | --- | --- |
| `Landing Page.mp4` | 1920×1080 (also a 640×360 rendition) | 25.24 s | H.264 + AAC | Homepage background behind VIEW PACKAGES. Muted autoplay is Squarespace’s native video behaviour. Asset id `9c97393a-f132-428d-82ba-6c9fc2b5d5f9`. |
| `Services - DJing.mp4` | 1440×1080 (also 480×360) | 10.625 s | H.264 + AAC | Packages page, under the two packages. Asset id `054aac7d-cb65-4c60-98ae-ce2540c0dfe1`. |

There is no self-hosted audio file.

### Embeds (leave hosted where they are)

YouTube Shorts on `/listen`, channel Slowverb, wrapped by Squarespace in `cdn.embedly.com`:

| Video id | Title from YouTube oEmbed |
| --- | --- |
| `diK4WrkekzA` | We cover Leisure at a wedding cocktail hour (not AI) |
| `q-MTp43FB88` | Seasons - Future Islands (Slowverb cover) |
| `YFEu8yIq5vU` | We played a cover of our favourite Portishead track at a wedding (not AI) |
| `8SH1hSsyEDA` | People enjoying the wedding cocktail hour while we cover Fleetwood Mac |
| `hcCoUFkUGeY` | Valerie - Amy Winehouse (Slowverb Cover) |

Spotify playlist embed on `/thanks` and `/referral-thanks`:

- Playlist id `33NRqVy8RjNefUxocdTvzF`
- Title: **SLOWVERB SELECTS**
- The embed shows tracks. Three visible at audit were Dive (Olivia Dean), Why Why Why Why (SAULT), and Wildfires (SAULT). The full track list was not exported.

Do not download and rehost the YouTube or Spotify media. Keep the embeds. Do download the Squarespace photos and the two mp4s when the build starts, and keep the highest rendition Squarespace will serve as the archived original.

## 5. Forms

Both forms are custom HTML inside Squarespace code blocks. They are not Squarespace’s native form backend. Both post with `fetch`, `Accept: application/json`, and on success set `window.location` to a thank-you path. No test submission was sent.

### Enquiry — `/contact`

- Action: `https://formspree.io/f/xnjneqog` (POST)
- Success path: `/thanks`
- Hidden `_subject`: `New website enquiry`
- Hidden `Form Type`: `Slowverb Enquiry`
- Hidden `_redirect`: `/thanks` (relative; the script normally redirects itself)

Fields:

| Label | Name sent | Required | Notes |
| --- | --- | --- | --- |
| First Name | `First Name` | Yes | Placeholder "Enter your first name" |
| Last Name | `Last Name` | Yes | Placeholder "Enter your last name e.g Smith" |
| Partner name | `Partner Name` | No | "If applicable" |
| Email | `Email` | Yes | Lowercased before send |
| Confirm Email | `emailConfirm` | Yes on the page | **Removed** from the payload before send. Live mismatch message. Paste is blocked. |
| Phone | `Phone` | No | |
| Where are you from? | `Town` | No | |
| Event Type | `Event Type` | Yes | Wedding, Engagement, Corporate, Birthday, Other |
| Event Date | `Event Date` | No | `type="date"` |
| Event Location | `Event Location` | Yes | "Enter venue/event location" |
| Did someone send you our way? | `Referred By Name` | No | |
| Referrer's Email | `Referred By Email` | No | Lowercased if present |
| Tell me a little about your event… | `Event Details` | Yes | Textarea, placeholder "Let’s boogie." |
| What’s your fav song right this minute | `Fav Song` | Yes | Placeholder "Enter your message" |

Spam controls on the enquiry form:

- Honeypot `website` (`#sv_website`), positioned off-screen, not `display:none`.
- Formspree `_gotcha`, `display:none`.
- Timer: submit is refused if the form has been open for under 3 seconds (`sv_started`).
- Confirm-email must match. The confirm value is not sent to Formspree.

Styling, from the page CSS, and confirmed in the rendered card:

- Card background `#f7f3ea`, padding 22px, radius 14px, max-width 740px.
- Inputs, select, and textarea background `#efede4`, radius 8px.
- Button background `#2b1a12`, white label, radius 10px. The label is "Submit".
- Two columns on desktop for the two pairs named above. One column at `max-width: 640px`.
- Error colour `#b00020`.

### Referral — `/refer-a-couple`

This is a **second** Formspree form. It does not use `xnjneqog`.

- Action: `https://formspree.io/f/mbdzkyyj`
- Success path: `/referral-thanks`
- Hidden `_subject`: `🎉 New Slowverb Referral`
- Hidden `Form Type`: `Slowverb Referral`
- Same card styling as the enquiry form. Button label: "Submit Referral".

Fields: Your Name (`Referrer Name`, required), Your Email (`Referrer Email`, required), Couple's Names (`Couple Names`, required), Couple's Email, Wedding Date, Wedding Venue, How do you know them? (Friend, Family, Work, Wedding guest, Other), Anything else (`Referral Notes`, optional).

Spam controls: off-screen honeypot `website`, `_gotcha`, and the 3-second timer. There is no confirm-email field.

### Form behaviour to keep

- AJAX submit. Do not do a full-page post unless JavaScript fails.
- Do not send the confirm-email field.
- Success must land on the existing thank-you paths so those URLs keep working.
- The relative `_redirect` value is a weak fallback if JavaScript does not run. Formspree’s own redirect expects an absolute URL. Worth fixing later, without changing the success path.
- Formspree’s dashboard (notification address, plan limit, spam filter) was not accessible. The form ids are public in the HTML; they are not secret keys.

## 6. Design system

Squarespace palette, from the theme CSS:

| Token | Value | Where it shows |
| --- | --- | --- |
| White | `hsl(0, 0%, 100%)` | Testimonial band, pill backgrounds |
| Light accent | `hsl(31.58, 56.44%, 80.2%)` | Page and footer peach. A computed sample was `rgb(233, 206, 176)` |
| Accent | `hsl(22.54, 88.72%, 61.76%)` | Orange headings, footer wordmark, slogan. Computed `rgb(244, 136, 71)` (`#F48847`) |
| Dark accent | `hsl(202, 32%, 51%)` | Blue "The Music Sounds Better With You" and the Musical Style panel |
| Black | `hsl(0, 0%, 0%)` | |
| Nav label | `#4a2a16` | Custom CSS, pill text |
| Carousel arrows | `#d7aa8c` | Custom CSS |
| Form card / field / button | `#f7f3ea` / `#efede4` / `#2b1a12` | Custom form CSS |

Layout settings: max page width 2000px, page padding `4vw`, transparent fixed header. In practice the header sits on the peach background above the hero, rather than over the photograph. After a small scroll, custom CSS adds a white 15% bar and a 12px blur.

Type:

- Squarespace loads **Epilogue** and **Open Sans**. Body and the H2 measured on the homepage computed as Open Sans.
- Custom CSS sets the slogan’s first line to Playfair Display italic (Libre Baskerville as the named fallback) and the second line to Inter 900. On the audit machine those lines rendered as an italic serif and a heavy sans.
- Custom CSS sets testimonial quotes to Cormorant Garamond italic, and the custom stylesheet imports that family from Google Fonts. At audit, Cormorant was **not** in the set of fonts the page had actually loaded. Playfair Display and Inter are named in CSS and are **not** imported by the page. Epilogue and Open Sans are the only families the page itself registered.
- A later build should host or import the families the design actually depends on, so the slogan and quotes do not depend on fonts installed on the visitor’s computer.

Squarespace global animations are off. Custom CSS still adds small hover lifts on buttons and a sheen on secondary buttons and carousel arrows. The build should keep the calm feel and not add new motion.

Header branding (the Squarespace logo/title) is `display: none`. The visible wordmark in the hero is inside the photograph. The visible wordmark in the footer is the H1 text "SLOWVERB".

## 7. SEO

| Item | Finding |
| --- | --- |
| Titles and descriptions | Present and specific on `/`, `/home`, `/packages`, `/listen`, `/contact`, `/thanks`, `/referral-thanks`. Missing on `/refer-a-couple`, `/image-host`, `/new-page`. |
| Canonicals | Main pages canonicalise to `https://www.slowverb.com.au/...`. Both `/` and `/home` canonicalise to the bare home URL. The Squarespace subdomain also canonicalises to `www.slowverb.com.au`. |
| Open Graph | `og:site_name` is SLOWVERB. `og:type` is website. Title, URL, and description match the page. Every page shares one OG image: the homepage photo, 1500×999, served as `http://` (not https) from `static1.squarespace.com`. |
| Twitter | `summary` card, not `summary_large_image`. Same http image. |
| Headings | Weak. The only H1 on each page is the footer wordmark "SLOWVERB". The homepage hero line is an H2. Packages’ title is an H4. Listen’s label is an H3 and the title an H2. Contact’s titles are H3s. Testimonial quotes are H2s. |
| Alt text | Good on the three packages photos. Empty on the hero, both logos, all Pavilion images, and the favicons. |
| Structured data | Two blocks on every page: `WebSite` (name SLOWVERB, url, **empty description**) and `LocalBusiness` (**empty address and opening hours**). No `MusicGroup`. No offers, no area served. |
| `sitemap.xml` | Lists `/home`, `/listen`, `/contact`, `/packages`, `/thanks`, `/image-host`, `/new-page`, `/refer-a-couple`, `/referral-thanks`. It does **not** list `/`. Priorities: `/home` is 1.0, the rest 0.75. `changefreq` is daily. `lastmod` ranges from 12 January 2026 to 22 April 2026. Image entries exist for home, packages, image-host, and refer-a-couple. |
| `robots.txt` | Squarespace’s default. It blocks a long list of AI crawlers and, for `User-agent: *`, blocks `/config`, `/search`, `/account`, commerce downloads, `/api/` (except UI extensions), `/static/`, and a set of query parameters (`author`, `tag`, `month`, `view`, `format=json`, and others). It points at the sitemap. |
| Internal links | Header and footer cover the five public sections. Footer home and the H1 point at `/home` while the header points at `/`. Enquiry and referral forms point at their thank-you URLs. Packages links to contact ("Get In Touch"). Homepage links to listen and packages. |
| Hreflang / second language | An English control is visible. No translated pages were found. `translationLocale` is en-US while the site language is en-AU. |

## 8. Links, redirects, and DNS

Observed, not changed:

| Request | Result |
| --- | --- |
| `https://www.slowverb.com.au/` | 200, no redirect |
| `https://slowverb.com.au/` and `http://` variants | 301/redirect to `https://www.slowverb.com.au/` |
| `https://slowverb.com.au/home` | Redirects to `https://www.slowverb.com.au/home` (stays on `/home`, does not collapse to `/`) |
| `https://bat-coyote-mftl.squarespace.com/` and `/packages`, `/home` | **200 on the Squarespace host.** It does not redirect to the custom domain. Canonical still points at www. |
| Trailing slash on `/listen/` and `/packages/` | 200, no redirect to the unslashed URL |

Public DNS at audit (read only):

- Nameservers: `ns-cloud-c1.googledomains.com` through `ns-cloud-c4.googledomains.com`.
- `www` CNAME: `ext-sq.squarespace.com`, which resolves to Squarespace addresses `198.185.159.144`, `198.185.159.145`, `198.49.23.144`, `198.49.23.145`.
- Apex `A` records: the same four Squarespace addresses.
- TXT: `v=spf1 -all`.
- `_dmarc`: `v=DMARC1; p=reject; sp=reject; adkim=s; aspf=s`.
- No MX records.

The domain is not set up to send or receive email. The registrar login was not accessible. The nameservers are Google Domains cloud DNS (Google Domains was acquired by Squarespace, so the console Sam uses may be Squarespace Domains). That was not confirmed from an account.

## 9. Third-party scripts and services

Loaded or requested by the public pages:

- Squarespace’s own CSS, font CSS, and `site-bundle` script. Required for the current site. It is how Squarespace serves the page. No separate Google Analytics, Google Tag Manager, Meta pixel, Hotjar, or similar tag was found in the HTML.
- `recaptcha` appears only inside Squarespace’s context JSON. A reCAPTCHA script was not found in the page.
- Cookie banner settings are present and **disabled**.
- Google Fonts, via `@import` in the Squarespace custom CSS, for Cormorant Garamond only. At audit that family had not loaded.
- YouTube, through Squarespace’s embed.ly wrapper, on `/listen`.
- Spotify iframe on the two thank-you pages.
- Formspree, contacted only when a form is submitted. No Formspree script tag.
- Instagram, Facebook, TikTok, YouTube, and The Pavilion Kitchen Instagram, as ordinary links.

No tracking IDs, API keys, or access tokens were found in the public HTML. Squarespace video playlists use expiring CDN signatures; those were not copied into this repo.

## 10. This repository

| Check | Result |
| --- | --- |
| Repo | `Slowverb-music/slowverb-website` |
| Default branch | `main`, one commit, README only |
| GitHub API `visibility` | **`public`** (`private: false`). The project brief described the repo as private. This audit did not change visibility. |
| GitHub Pages | Not enabled. The Pages API returns 404. `has_pages` is false. No CNAME, no workflow. |
| Secrets in the repo | None. The repo has no site code. |
| Branches created before this audit | None |

## 11. Could not be accessed

- Squarespace admin: drafts, the full asset library, pages that are not linked and not in the sitemap, form history inside Squarespace, commerce products, analytics.
- Whether any photo exists in the library at a higher resolution than the page reports. For the files above, the reported original size is the best figure available. `Guitar and synth jam` really is only 585×877. The two logos really are 205×205 in the page data.
- The original camera files, or a video master larger than the HLS renditions.
- A full export of the Spotify playlist.
- The Formspree account: which inbox receives each form, the plan and monthly limit, and spam settings.
- The domain registrar login, and which product now hosts the Google Domains nameservers.
- Google Search Console and any Squarespace analytics numbers.
- Whether `/new-page` and `/image-host` are intentional.
- A published contact email or phone. There isn’t one on the site.
- Package prices. They are not published. Do not invent them.
