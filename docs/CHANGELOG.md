# Changelog

## 2026-12-04 — homepage header

On the homepage only, the menu sits on the hero photo instead of a beige bar. It stays put while you scroll, and turns into the peach bar once the photo has gone. Other pages are unchanged.

## 2026-12-04 — slogan spacing and mobile width

The Pinyon Script line spacing is a little tighter on the home slogan and in the footer. On a phone, the packages page no longer grows wider than the screen, so the Get In Touch film and the FAQ block run edge to edge. The film’s still picture sits behind the video, so the button stays readable if the video has not started.

## 2026-12-04 — Pinyon Script slogan

“Memories for a Lifetime” on the home page and in the footer now uses Pinyon Script, a formal script (SIL Open Font License, file in `src/fonts/`). It is set in title case, with no uppercase transform and no synthetic bold or italic. The colour stays `#f48847`. The home line is larger than the previous serif so the script has a similar width, and the line spacing leaves room for the swashes. IM Fell English is no longer in the built site.

## 2026-12-04 — slogan typeface

The words “Memories for a lifetime” now use IM Fell English Italic, a free storybook serif (SIL Open Font License, file in `src/fonts/`). This is the large orange line on the home page and the same line in the footer on every page. The colour, uppercase treatment on the home line, and the footer’s title case stay as they were. SOUNDTRACKED and every other heading are unchanged. The home line’s line spacing is opened slightly so the italic R does not collide with the line below.

## 2026-12-04 — heading weight

Large Open Sans titles now use the Bold file. Squarespace asks for Regular, but its Open Sans Regular draws as heavily as the current Bold cut. The slogan uses Tinos Italic, which is the font the live page actually paints when Playfair Display is not available. SOUNDTRACKED uses Inter Bold, the face the live page paints for a requested weight of 900.

## 2026-12-04

The Refer a Couple offer is withdrawn on the new site. The live Squarespace site was not changed.

- Removed the Refer a Couple pill from the header and the footer.
- Removed the referral form and the `/referral-thanks` page.
- `/refer-a-couple` and `/referral-thanks` are small redirect pages to `/`, with a meta refresh, a canonical link to `https://www.slowverb.com.au/`, and `noindex, nofollow`.
- Both URLs are out of `sitemap.xml`.
- The old copy is in `content/archive/`. Photographs stay in `media/originals/`.
