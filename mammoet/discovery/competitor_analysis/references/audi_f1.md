# Audi Revolut F1 Team: reference card

- URL: https://www.audif1.com/en
- Type: inspiration (not a competitor, not scored)
- Checked on: 2026-10-20, logged out, desktop browser at 1024 px wide, non-essential cookies denied. Race week shown: R18 United States Grand Prix (Austin, 23 to 25 October 2026).

## Client's words

- "content-first strategy and how they integrate their social media channels on the website"
- Animations "only when they have something cool"
- "bento box principle, working in small bite size boxes"
- Motto: "never let the user get lost"
- Screenshot: a "Top stories" row of story circles and story cards.

## What the pattern is and how it works

### 1. Top stories (the screenshot)

1. Under the hero sits the heading "Top stories from Audi Revolut F1® Team" ([audif1.com/en](https://www.audif1.com/en)).
2. Row 1 is a horizontal strip of round thumbnails with a red ring, labelled per race or theme: "R17 | Singapore", "Collect Team Cards", "Shop Singapore", "R16 | Sepang", "R15 | Baku Recap", "R14 | Madrid Recap", "R13 | Monza Recap" and more. An arrow button scrolls the strip.
3. Row 2 is a strip of portrait cards with a "NEW" badge: "Allan EOD", "Race Hype Singapore", "Strike a Pose", "Drivers Parade Singapore", "It's Race Day!", "Special Suits Photoshoot", "Rain in Singapore".
4. Clicking a circle opens a full-screen vertical story viewer, like Instagram Stories. The URL changes to `#stories/<id>`. The first time, a help overlay explains the gestures: click to go forward, pause icon, click left edge to go back, arrows to move between stories.
5. Inside the viewer: progress bars at the top, mute, pause and close buttons, previous and next story arrows, a location tag ("Baku, Azerbaijan"), and a call to action button at the bottom ("All Baku Updates.").
6. The widget is third-party. The page loads `stories.usestoryteller.com/amp/.../amp-story-player-v0.js` and an `<amp-story-player>` element; the container class is `storyteller` ([audif1.com/en](https://www.audif1.com/en), DOM inspected 2026-10-20). Storyteller is a third-party stories platform. The stories are vertical social-style video and photo, but they are hosted in Storyteller, not embedded from Instagram or TikTok.

### 2. Bento race-week dashboard

1. Below the stories, a grid of rounded tiles of different sizes ([audif1.com/en](https://www.audif1.com/en)):
   - Large tile: "R18 | Austin", "All about Texas", dates, image, "Explore more".
   - Schedule tile: "United States", dates, a "My Time" toggle that switches session times to the visitor's time zone, "All dates" button.
   - Track tile: circuit map with checkboxes for Corners, SMZ and Overtake, and a "Track details" accordion.
   - Weather tile: "Austin, Today 20.10.26", temperature, hourly forecast.
   - Promo tile: "COMMUNITY EXCLUSIVE, Limited Edition Wallpaper", "Download now".
2. Each tile does one job. The grid changes every race week.

### 3. The rest of the homepage, in order

Hero with countdown ("3 days 06 hrs 06 mins") and two buttons "Follow our journey" and "Follow the GP"; stories; bento race grid; "Win a signed miniature helmet" with a GABICO Challenge video; "All for One" people feature; "Every race. Every story. One collection." (team cards); adidas collection; "Build the Audi R26 in Singapore colors" configurator teaser; "On Track. In Focus." news carousel; car showcase; partner row; careers; closing "We are ready." ([audif1.com/en](https://www.audif1.com/en)).

- News carousel: about 80 article cards on the homepage, all the same size (222 x 398 px at 1024 px viewport), in one horizontal row. Headings are short and punchy ("Our first rodeo.", "Marina Bay at a glance.", "9 Things you didn't know.") ([audif1.com/en](https://www.audif1.com/en), measured in DOM).
- Animation: the promo, feature and careers blocks use muted looping background video. The race-week grid area was blank until scrolled into view, so content is revealed on scroll. The interactive elements seen were the story viewer, the race-week tiles and the carousels.

### 4. Wayfinding ("never let the user get lost")

- Header: logo, profile icon, burger. The burger opens a numbered menu: 01 News, 02 Races, 03 Team, 04 R26, 05 Store, 06 Audi, 07 Revolut, 08 Partners, 09 Careers, plus a language choice English / Deutsch ([audif1.com/en](https://www.audif1.com/en)).
- The homepage is always anchored on "the next race": hero, countdown, stories and bento grid all point to the same event.
- Footer: Team, Official Store, Careers, Corporate, News & Media (Latest News, Content Hub), social icons (TikTok, Instagram, YouTube, Facebook, Threads, X), partners, legal.

### 5. Social integration, what it really is

- No embedded social feed on the homepage. Social appears as footer icons and as the Storyteller stories, which look like social but are hosted separately.
- A separate press site, [contenthub.audif1.com](https://contenthub.audif1.com/), "for media professionals, broadcasters and news services": releases, image albums by event, videos (some "Add to cart"), calendar and team info.

## Section types it implies

1. Stories rail (circles) with full-screen vertical story viewer
2. Story card rail (portrait cards, "NEW" badge)
3. Event hero with countdown and two actions
4. Bento grid of mixed tiles (feature, schedule, map, weather, download)
5. Schedule tile with "local time" toggle
6. Interactive map tile with layer toggles
7. Full-bleed looping-video promo with one button
8. People feature ("All for One", meet a person)
9. News carousel of equal portrait cards with category tag
10. Product or configurator teaser (vertical video)
11. Partner row (three image cards)
12. Careers band with video
13. Closing statement with one button
14. Numbered full-screen menu overlay

## Fit for Mammoet

- Stories rail: **adapt**. Mammoet's best social content is vertical project video. A rail per live project ("Kiruna church", "Sarnia lift") fits. Build it as our own section fed from the CMS, not a Storyteller subscription, unless the client wants to pay for one.
- Bento grid: **adapt**. Swap "race week" for "project in motion" or "crane of the month": key numbers (tonnes, metres, hours), a map tile, a schedule tile, a video tile.
- Countdown and local time: **adapt** only for real event moments (move night, big lift day, trade show).
- Looping video promos: **adopt**, sparingly, as the client said.
- Store, configurator, giveaways: **avoid**. Fan-retail features with no Mammoet equivalent.
- Content hub for press: **adapt**. Mammoet has a large photo and video archive; a press page with downloads fits.

## Scope flags

- Story viewer: third-party (Storyteller) or a custom full-screen player. Either is beyond a standard CMS section. Needs video hosting and vertical video assets.
- Bento tiles with live data (weather API, local-time conversion, interactive SVG track map): custom components plus external API.
- Looping background video: needs video hosting and performance work.
- Content hub with cart and login: separate product, out of scope.
- Language switch EN / DE only.

## What changed since our 8 Oct research

Our notes in `research_notes/Mammoet competitor research framework/content_and_social.md` (checked 2026-10-08) said: no embedded social feeds, native HTML5 video, no YouTube embeds, nav with "Latest News" and "Content Hub", about 17 articles a month, and race articles of about 450 words.

New today:
- The "Top stories" rail exists and is powered by Storyteller (third-party). The 8 Oct notes did not record it.
- The bento race-week grid (schedule with "My Time", track map, weather, wallpaper download) was not recorded on 8 Oct.
- The race in focus moved from Singapore to Austin (R18, 23 to 25 Oct), so the homepage rotates fully per race week.
- The burger menu items are now written out above (01 News to 09 Careers, EN / DE).
- Content Hub is a separate subdomain for press, with a cart for some videos.

Still true: no embedded social feed on the homepage; social is footer icons.

## Not verified

- Mobile layout: not checked.
- Whether story circles and cards are the same Storyteller feed or two feeds: not checked.
- How editors publish stories (Storyteller CMS or the site's own CMS): not checked.
- Whether stories reuse the exact Instagram or TikTok videos: not checked.
- Race page and article page bento layouts: not checked today.
- Content Hub login and cart rules: not checked beyond the landing page.
