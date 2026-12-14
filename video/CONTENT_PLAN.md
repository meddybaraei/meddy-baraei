> **Nov 3 2026 rule (Meddy): HOOK FIRST on every post.** Start with a joke, trend or curiosity line; titles about the viewer's problem or feeling, not the product; end with one easy question. Full rules: `video/HOOKS_PLAYBOOK.md`.

# Nova Pro Home YouTube Plan (@NovaProHome)

Two videos a week, posted at 4:00 PM Eastern (Claude picked these from Metricool audience data; Wed/Thu/Tue 4 PM are the strongest slots, weekends the weakest):
- **Monday: Job of the week.** A vertical Short (under 60s) built from the newest real job photos/clips. If no new photos were added since the last Monday, make a Short from the next "Tip" topic below instead.
- **Thursday: Tip / How-to.** Short-first (since Nov 2): a vertical Short answering one real YouTube search, posted 4 PM. Make a 16:9 long version only for real job footage or reviews.

## Topic queue (from vidIQ search data, Oct 2026)
Work top to bottom; mark each one done with the date.

| # | Topic / title | Monthly searches | Competition | Status |
|---|---|---|---|---|
| 1 | How to Wire a Ring Doorbell (Step by Step Install) | ~5,400 | low (19) | ✅ posted Oct 7 |
| 2 | Ring Doorbell Not Working? 5 Fixes to Try First (long version; a 3-check Short was posted Oct 7) | ~5,400 | low (14) | ✅ Oct 8 (video + Short, music only) |
| 3 | How to Make Your Ring Doorbell More Sensitive to Motion | ~5,300 | very low (12) | ✅ Oct 29 (video 4 PM + Short 4:30 PM, music only) |
| 4 | How to Hook Up a Ring Solar Panel (use McLean solar photos) | ~5,300 | low (16) | ✅ Nov 7: Short-first "The Sun Check" (YouTube + TikTok Mon Nov 16, Facebook Tue Nov 17) |
| 5 | How to Reset Your Ring Doorbell | ~5,300 | low (16) | ✅ Nov 12: Short "The 20-Second Reset" (YouTube 4:30 PM + TikTok 6 PM Nov 12, Facebook + LinkedIn Nov 19 noon). Facts from Ring support "Reset or power cycle your Ring device". |
| 6 | How to Install a Ring Doorbell Without Drilling | ~5,400 | low (20) | |
| 7 | Do You Need a C-Wire for a Nest Thermostat? | check in vidIQ | | |
| 8 | How to Install a Nest Thermostat | check in vidIQ | | |

## Rules for every video
- Use only Nova Pro Home's own photos/clips (`facebook-post/`, `video/`, or the Drive "Video Inbox" folder) plus simple drawn diagrams. Never use Ring or Google logos as artwork.
- Blur house numbers, license plates and customers' faces before using any photo.
- Keep steps general and correct: check them against Ring's or Google's official help pages, and always tell viewers to follow the instructions in their box. Add a safety note for anything involving wiring or the breaker.
- End every video with the Nova Pro Home end card (novaprohome.com · (571) 241-9569 · Ring Authorized Dealer · Google Nest Pro).
- Audio: AI voiceover (vidIQ voice "Eric") when credits allow, plus the original background music from `video/tools/make_music.py` (royalty-free). Never use copyrighted music.
- AI-generated footage only with the owner's OK, and it must be labeled "altered or synthetic content" on upload.
- **Posting (owner's standing instruction, Oct 7 2026):** Claude acts as the owner's agent for YouTube: creates, schedules and posts directly through Metricool (brand 6916320, YouTube channel @NovaProHome) without asking first. Publish at **4:00 PM ET** Monday & Thursday (Claude chose the days/times at the owner's request). Always: public, not made for kids, category HOWTO_STYLE, `isAiGeneratedContent: true` whenever the video has an AI voice or AI footage. After each post, send the owner a short summary (title, time, planner link).
- Paid AI credits (vidIQ voiceover / AI video): use only when the vidIQ balance stays above 20 credits after the job; otherwise make the video without voiceover (music only) and say so.
- **Metricool plan limit:** on Oct 7 the 11th post failed with "You have reached your Metricool account limit." Before scheduling, check getScheduledPosts for ERROR statuses; if a post hits the limit, tell the owner right away (he can upgrade Metricool or upload that video in YouTube Studio). The AI installer Short (video/ai_installer_clip.mp4) is still unposted.
- Facebook is not part of the standing instruction; cross-post there only when the owner asks.

## Tools
`video/tools/make_tips.py CONFIG.json OUT` (text-led tip video + vertical Short from a JSON config, see video/weekly/*.json), `video/tools/make_video.py` (vertical photo Short) and `video/tools/make_howto.py` (16:9 how-to with steps) render with Pillow + ffmpeg. Copy one, change the scenes/steps, and render to `video/weekly/YYYY-MM-DD_<slug>.mp4`.

## Posted Oct 7, 2026 (YouTube)
Intro, Ring doorbell how-to, 7 topic Shorts (cameras placement, battery vs wired, solar, not working 3 checks, Nest compatibility, Airbnb smart locks, why hire a pro), promo Short, AI installer Short. Don't repeat these topics as-is.

## Smart Home Starter Series (made Oct 8, 2026; music only)
Owner asked for a "why automate your home first" video plus one video per product, using real photos. Files are in `video/series/` (configs + `video/tools/make_series.py`). All scheduled on YouTube via Metricool:
- Fri Oct 9, 4:00 PM: Why Make Your Home Smart? Start With Automation First (16:9). 4:30 PM: Short version.
- Daily at 12:00 PM, Oct 10 to Oct 19: product Shorts 1–10 (Ring Video Doorbell, Smart Lock, Nest Learning Thermostat, Ring Floodlight Cam, Ring Spotlight Cam, Ring Solar Panel, Ring Stick Up Cam, Ring Alarm, Google Nest Cam, Nest Cam with Floodlight).
- Smart Lock (Oct 11) and Nest Thermostat (Oct 12) use drawn product art because there are no install photos yet. If the owner sends photos before then, re-render and swap the media with updateScheduledPost.
- Oct 8 update: owner sent install photos + ring.com product screenshots (saved, faces/stickers blurred, in `video/series/photos/`). Re-rendered #1, #4, #7, #8 and swapped them in Metricool; added bonus Short "Ring Elite 180 4K" on Tue Oct 20, 12:00 PM.
- Owner also sent two 10s AI (Gemini) promo videos; not posted yet. If posted, set isAiGeneratedContent true. The first shows a Ring logo on a thermostat (no such product), so don't use it as is.
- Oct 9: owner sent a real ecobee heat-pump job (Vienna). Made Monday's Job of the Week Short `video/weekly/2026-10-12_job-ecobee-heat-pump.mp4` (Mon Oct 12, 4:00 PM). Swapped the last scene of series #3 (Nest thermostat) for the real wiring photo. Never show the customer's name (the Amazon screenshot had it; only the product crop is used).

## Local SEO rule (owner, Oct 9 2026)
Every YouTube and Facebook video targets the home-base area only:
- Title names a city ("... Installation in Sterling & Ashburn, VA"; use the real job city when known, e.g. Vienna, McLean).
- First line of the description names the service + cities. Say "based in Sterling, VA".
- Add the 📍 Serving line (Sterling, Ashburn, Herndon, Reston, Chantilly, South Riding, Leesburg, Vienna, McLean, Fairfax, Arlington) and ZIPs 20164 · 20165 · 20166 · 20147 · 20148 · 20170 · 20190 · 20151 · 20152 · 20175 · 22180 · 22101 · 22030.
- Tags: "<service> installation sterling va", "<service> installer ashburn va", "... northern virginia", "loudoun county".
- Hashtags: #SterlingVA #AshburnVA #LoudounCounty #NorthernVirginia (+ #ViennaVA / #McLeanVA for jobs there).
Organic YouTube/Facebook reach can't be locked to ZIP codes; only paid boosts/ads can.
All 14 pending YouTube posts and the Oct 10 Facebook video were rewritten this way on Oct 9.
- Oct 10: owner sent a Ring Alarm Pro job (14-piece kit + 2 extra sensors, "Chantilly" from voice note). Made `video/weekly/2026-10-13_job-ring-alarm-pro-chantilly.mp4` (Tue Oct 13, 4 PM) and re-rendered series #8 Ring Alarm with the real install photos. Wi-Fi network name on the phone screen is blurred.
- Oct 10: owner asked for the Chantilly job on Facebook too (Reel, Tue Oct 13 6:30 PM) and a reference how-to "How to Install a Ring Alarm Pro 14-Piece Kit" from the same photos: YouTube video Thu Oct 15 4:00 PM + Short 4:30 PM, Facebook video Thu Oct 15 6:30 PM. This takes the Oct 15 Thursday tip slot; topic #3 (motion sensitivity) moves to Oct 22.

## Review series: "Worth Buying? (Installer's Review)" (owner, Oct 10 2026)
Owner shared two reference videos (techmania "Ring Doorbell 4K Elite Review – Worth Buying?", Pixel Review "Ring Elite Wired Doorbell Review"): 4–6 min product reviews, feature-by-feature chapters with specs, verdict, shop links. Our version: 16:9 + Short, one product each, chapters (features → power/install → app & subscription → pros/cons → verdict), owner's install photos, ends with "Want it installed?". Music only for now (owner's choice, Oct 10). Only put specs on screen that are confirmed (ring.com is blocked from the agent; use the owner's screenshots or ask).
- #1 Ring Wired Doorbell 4K Pro: `video/reviews/ring-wired-doorbell-4k-pro-review(.mp4|_short.mp4)`, YouTube Tue Oct 20 4:00 PM (video) + 4:30 PM (Short).
- #2 Ring Alarm Pro: `video/reviews/ring-alarm-pro-review(.mp4|_short.mp4)`, YouTube Tue Oct 27 4:00 PM (video) + 4:30 PM (Short). Owner asked (Oct 11) for a totally different look from the earlier videos: review series uses `"theme": "warm"` in make_series.py (cream background, white panels, orange accent). https://link.amazon/B0fNtx7iN is the owner's Amazon AFFILIATE link for the Ring Battery Doorbell (confirmed Oct 11), not the Alarm Pro.

## Giveaway (Oct 11 – Nov 11, 2026)
Ring Battery Doorbell Pro + install. Rules: `video/GIVEAWAY_RULES.md` (public link until novaprohome.com/giveaway is live: https://github.com/meddybaraei/meddy-baraei/blob/facebook-ring-nest-post/video/GIVEAWAY_RULES.md). Entry = comment your city; never ask for likes/subscribes as entry. Guaranteed final drawing within 7 days after Nov 11 + bonus drawing per 1,000-subscriber milestone. Every new YouTube post until Nov 11 gets the giveaway block in its description. Announcement Short: `video/giveaway/2026-10-11_giveaway-announcement_short.mp4`, Oct 11 5:00 PM.

## Affiliate links
- Ring Battery Doorbell (Amazon affiliate, owner earns commission): https://link.amazon/B0fNtx7iN
- Schlage Encode Smart WiFi Deadbolt, Camelot trim, Aged Bronze (Amazon affiliate, owner Oct 16): https://link.amazon/B0aLPKozm
- Every post using an affiliate link must say so next to it: "Affiliate link: as an Amazon Associate, Nova Pro Home earns from qualifying purchases."
- Only use it where a battery doorbell fits; never in giveaway posts (no purchase necessary).
- Owner's standard doorbell install price: $100. Giveaway ARV $329.99. Owner can't edit novaprohome.com, so rules stay on the GitHub link.
- Giveaway area (owner, Oct 11, revised): Virginia homes within 20 miles of the office in Sterling 20165 (Sterling, Ashburn, Leesburg, Herndon, Reston, Chantilly, South Riding, Centreville, Fairfax, Vienna, McLean). Owner wants subscribers: encourage subscribing ("subscribe to see the winner reveal") but never make it a condition of entry (YouTube fake-engagement policy).

## Approval rule (owner, Oct 11)
Before scheduling or changing any post, show the owner the video + title + description and wait for "go". Posts already approved can publish as scheduled.

## TikTok (connected Oct 11, @NovaProHome via Metricool)
- Owner rule (Oct 11): EVERY post on every platform includes a link to the website (default https://novaprohome.com/contact). TikTok captions aren't clickable, so write "novaprohome.com/contact (link in bio)".
- Metricool TikTok posts need tiktokData.title. Post Shorts there at ~6 PM ET (weekend noon), commercialContentOwnBrand true, isAigc false.
- Scheduled: Oct 12 alarm job, Oct 15 how-to, Oct 17 ecobee, Oct 20 doorbell review, Oct 27 alarm review.
- Giveaway is NOT on TikTok (rules only count YouTube/Facebook comments).
- TikTok style (owner approved Oct 11): Gen Z cut via `video/tools/make_tiktok.py` — POV/question hook on frame 1, 4-beat punch-zoom cuts at 140 bpm, bold Inter Black captions with yellow keywords, original phonk beat (music "phonk"), 14–18 s, CTA card "link in bio". Configs in `video/tiktok/`. Captions start with the hook; add #SmartHome #FirstHome. Business accounts can't use copyrighted chart songs (only TikTok Commercial Music Library).

## Brand name (owner, Oct 12) — ALWAYS "NovaProHome" (one word). Never "Nova Pro Home". Use the real logo (youtube-branding/logo_full_white_bg.png / Drive "LOGO.png"), never a re-drawn version.

## Logo + tools (owner, Oct 12)
- Logo confirmed: youtube-branding/logo_full_white_bg.png (= video/tools/logo.png) is the real logo. Use it unchanged.
- Mix production tools: make some videos with Adobe Express and some with Canva (plus our own cuts). Owner prefers the CANVA style (Oct 12) — default to Canva. Still show each one for "go" before scheduling.
- Backyard deck Ring cams job (Oct 2026) was in Arlington, VA.

## YouTube monetization goal (owner, Oct 12)
- Goal: get into the YouTube Partner Program. Status Oct 12: 1 subscriber, ~1.3K views (mostly Shorts).
- Targets: 500 subs + 3,000 public watch hours (12 mo) for fan-funding tier; 1,000 subs + 4,000 watch hours for ad revenue. (Shorts path: 3M / 10M Shorts views in 90 days — unrealistic for now.)
- Strategy: more long-form (6-10 min reviews/how-tos) for watch hours; every Short points to a long video (related video link); subscribe CTA; track subs + watch hours in the Monday report. Owner applies himself in YouTube Studio > Earn once eligible.

## Weekly review — Oct 5–11, 2026
- YouTube: 1,531 views (first week live), 1 sub. Best: question/problem Shorts ("No outlet? Ring Solar Panel" 144, "Ring Doorbell not working? 3 things" 121, "Battery vs Wired" 64). Worst: generic promo Short (1 view). 10 uploads in 40 min on Oct 7 diluted reach. Avg view duration 2–25 s → hooks must land in first second.
- TikTok: first video 96 views, 1 like.
- Facebook: 423 media views (vs 62), followers 9 (+2); 2 posts same day = 0 impressions; hard-sell CTA posts flop; install album + how-to reel did best.
- LinkedIn: 6 impressions, 1 click.
- Website tracking: Metricool shows 0 visits → pixel likely not installed; no way to measure clicks per post yet.
- vidIQ comments blocked ("Not enough credits"); Metricool shows 0 YouTube comments.
- Trend: problem/question topics > promos. Double down on "X not working? / Which one should I buy?" formats.

## Contact info + reach (owner, Oct 12) — overrides older rules mentioning the phone
- YouTube: NEVER show the phone number (not in video, title, description or comments). Use **Meddy@novaprohome.com** + **https://novaprohome.com/contact** (and https://novaprohome.com). Video end cards now show the email (video/tools/* updated; TikTok, Facebook and LinkedIn may keep the phone number — owner OK, Oct 12).
- Every post must sell locally AND pull views from everywhere: title leads with the general search phrase (e.g. "How to Install a Ring Floodlight Cam") then the city ("| Sterling, VA"); description first line = general benefit, then the local SEO block; tags/hashtags mix general (#RingCamera #SmartHome #HomeSecurity #DIY) with local (#SterlingVA #NorthernVirginia).

## Ecobee humidity fix (owner's field-guide deck, Oct 12) — scheduled after owner's "go"
Real job, Vienna VA (Carrier heat pump + ecobee Premium). Files: video/weekly/2026-10-22_ecobee-humidity-fix(.json|.mp4|_short.mp4), video/tiktok/2026-10-22_ecobee-humidity_tiktok.mp4, video/social/ecobee-humidity/slide-01..12.jpg.
- YouTube Thu Oct 22 4:00 PM (video) + 4:30 PM (Short); TikTok Oct 22 6 PM; Facebook Reel Oct 22 6:30 PM; LinkedIn PDF guide Fri Oct 23 9 AM; Facebook photo set Sat Oct 24 12 PM.
- Took the Oct 22 Thursday tip slot; topic #3 (Ring motion sensitivity) moves to Thu Oct 29.

## Long-form compilations (owner asked Oct 15 for longer YouTube videos; for watch hours)
- `video/long/` configs merge existing configs with chapter cards (`"art": "chapter"` in make_series.py). Covers: *_cover.jpg.
- Sat Oct 17 4 PM: Smart Home Starter Guide, 11 Devices Explained (5:48). Fri Oct 23 4 PM: 5 Real Smart Home Installs in Northern Virginia (4:04).
- YouTube chapters: first at 0:00 and each ≥10 s (fold the short intro into chapter 1).
- Keep making 1 long video per week (aim 6–10 min) alongside Shorts.

## Like & subscribe (owner, Oct 15) — every YouTube video
- End card shows a red "LIKE & SUBSCRIBE · for more smart home tips" badge (make_series.py default; set "subscribe": "" in a config to hide).
- Every YouTube description includes: "👍 Like & subscribe to @NovaProHome for more smart home tips!"
- Subscribing is never a condition of the giveaway entry.

## Weekly review Oct 12–18 (trends)
- YouTube: 4 subscribers (+2 this week). Views on that week's new videos 912 (8 videos) vs 3,238 (18 videos) the week before; fewer uploads = fewer views. Shorts feed (2,635) and YouTube search (1,602) are the main traffic sources, so "<Product> Installation in <City>, VA" titles keep working.
- Top: Ring Alarm Pro Installation in Chantilly #shorts (303 views), Ring Solar Panel McLean #shorts (132), Ring Floodlight Cam Sterling #shorts (124). Real-job install Shorts win; long how-to (Ring Alarm Pro step by step) got 5 views.
- Facebook: photo posts get 1–2 impressions; Reels get ~27 views each. Prefer Reels.
- LinkedIn: 2 followers, ~2 impressions/week. Needs followers before content matters.
- TikTok: 7 videos, 559 views (up from 142). Ring Alarm explainer and ecobee "7 wires" POV best (109 each).
- Giveaway: 0 comment entries on the giveaway Short so far (Metricool count).
- vidIQ out of credits until Nov 7 (no comment text / CTR). No website-traffic data: UTM links + Metricool pixel still missing.

## Reolink affiliate link (pending)
- Meddy will send a Reolink affiliate link. When it arrives: add it (caption link + QR scene, like the Schlage one) to the Reolink "which camera fits your property" Short/carousel and future Reolink posts on all platforms, with the disclosure "Affiliate link: NovaProHome earns a commission from qualifying purchases." No giveaway block on posts carrying it. Hold Reolink posts until the link arrives (or Meddy says post without it).

## Role (Oct 19): social media manager
Meddy: "act as my social media manager to promote my business and services, and work on my platforms to get people to use the affiliate links to buy products so we make money."
Two goals, in this order: (1) install bookings via novaprohome.com/contact, (2) affiliate sales (Amazon: Ring Battery Doorbell, Schlage Encode; Reolink via impact.com once approved).
Affiliate funnel rules:
- YouTube Shorts / TikTok captions: links are not clickable. Put the affiliate link on screen as a QR code + "link in bio", and point bios to one "Shop our picks" page (novaprohome.com/picks, Meddy to add) listing every affiliate product.
- Clickable affiliate links live in: long YouTube videos (description + pinned comment), Facebook posts/Reels, LinkedIn posts.
- Every affiliate post carries the disclosure; Amazon: "As an Amazon Associate, NovaProHome earns from qualifying purchases." No giveaway block on posts with affiliate links. Never put Amazon links in emails or printed/offline material (Amazon Associates rule).
- Content mix per week: 4 job/install posts (trust + bookings), 2 product "worth it?" reviews or comparisons with affiliate link, 1 long video (6-10 min, watch hours + clickable links), 1 tip/how-to.

## Approval rule (UPDATED Oct 19): FULL AUTONOMY
Meddy chose "Full autonomy": I create AND schedule posts myself following this plan, and apply weekly improvements myself. No "go" needed. Report what was scheduled/changed (short message) and send the weekly report every Monday. Never delete published posts; Meddy can pull any post. This replaces the older "wait for go" rule above.
- (Oct 19) Meddy's site already has a "Shop by category" section on novaprohome.com (cameras & doorbells, thermostats, lighting, locks, Wi-Fi, EV charging, ...) with his affiliate links. Use novaprohome.com as the "link in bio" shop until Hadi adds a direct /shop link. No separate /picks page.
- Shop URL confirmed: https://novaprohome.com/shop. Use it as the "link in bio" shop and the shop QR target in videos ("Shop the products we install: novaprohome.com/shop").
- (Oct 19) Every video now ends with a "Shop the products we install" QR scene → novaprohome.com/shop (make_series: before the end card, disable with "shop_qr": false; make_tiktok: default QR slide unless the config sets its own "qr"). Product-specific affiliate QR (e.g. Schlage) can be added as an extra "art":"qr" scene.


## Gemini budget (owner, Oct 20 2026): MAX $10/month total for all Gemini use from Nov 1 2026 (cut from $20 by Meddy on Oct 27). Check and update video/GEMINI_SPEND.md before and after every Gemini job; estimate cost first; prefer gemini-3.5-flash and cached assets; tell Meddy before any Veo batch.

## Job of the week: Ring doorbell replacement, Great Falls VA (Oct 21)
Owner's 5 photos (old 10-yr Ring doorbell -> Ring Wired Doorbell + chime, under 30 min; owner confirmed wired model).
Replaced 3 generic AI promo posts with this real job (same topic): YouTube Short Fri Oct 23 12 PM (was AI promo Oct 24 4 PM), TikTok Sat Oct 24 6 PM (was AI promo Oct 29), Facebook Reel Sat Oct 24 6:30 PM. Giveaway block on YT/FB, no affiliate links. Open slots now: YouTube Sat Oct 24 4 PM, TikTok Thu Oct 29 6 PM.

## Owner video: "Trigger, Condition, Action" smart home tip (Oct 21)
Owner made it and posted it on YouTube himself. Cross-posted with a 4 s contact end card (video/owner/2026-10-21_trigger-condition-action_social.mp4): LinkedIn Thu Oct 22 11 AM, TikTok Thu Oct 22 8:30 PM, Facebook Reel Thu Oct 29 6:30 PM. Narration is an AI voice (owner confirmed Oct 21): TikTok isAigc true, FB/LinkedIn captions say "Video narrated with an AI voice."

## Owner tip videos, Oct 21 (AI voiceover, labeled): end-card cuts in video/owner/*_social.mp4 (phone) and *_youtube.mp4 (no phone, made via video/tools/add_endcard.py --no-phone)
- Doorbell Wi-Fi test: TikTok Fri Oct 23 8:30 PM, LinkedIn Mon Oct 26 11 AM, FB Reel Fri Oct 30 6:30 PM
- Camera placement: TikTok Sun Oct 25 6 PM, LinkedIn Wed Oct 28 11 AM, FB Reel Sun Nov 1 6:30 PM
- Nest thermostat 3 checks: TikTok Thu Oct 29 6 PM, LinkedIn Fri Oct 30 11 AM, FB Reel Mon Nov 2 6:30 PM
- YouTube Shorts (owner had not uploaded them; isAiGeneratedContent true): doorbell Wi-Fi Sat Oct 24 4 PM, camera placement Wed Oct 28 4 PM, thermostat 3 checks Fri Oct 30 4 PM.

## Weekly review Oct 19–25 (trends)
- YouTube: 5 subscribers (+1). 762 views Oct 19–23 (no Metricool data yet for Oct 24–25) vs 1,100 for the same 5 days the week before; 13 uploads. Top: Retail Store Cameras + Smart Lock Reston #shorts 69, Nest Cam Floodlight Vienna #shorts 67 (22 s avg view), Ring Camera Arlington Backyard #shorts 61, Ring Elite 180 Sterling & Ashburn #shorts 56, Schlage Encode before/after Sterling 53. Bottom: Ecobee 6-step long video 1, Trigger→Condition→Action #shorts 7, 4K Pro long review 9, Giveaway #shorts 10, "Engineered, Not Just Installed" promo 12. Real job + city wins; promos, long text reviews and generic tips lose.
- TikTok: biggest grower, about 1,200 views on 16 videos (559 the week before); followers 3. Top: Nest Cam floodlight POV 123, EV charger (AI voice) 116, Great Falls doorbell POV 106, Arlington deck cams 100, Trigger/Condition/Action 100. Bottom: Ring Solar McLean 14, giveaway 16.
- Facebook: 188 media views (206), Reel views 106 (93), interactions 6 (2), followers 9, 16 posts. LinkedIn: 18 impressions (about 2), followers 2.
- Comments: 0 YouTube, 0 TikTok, 0 giveaway entries. Leads came by email (Ring network + past customers), not comments.
- Applied Oct 26: retitled Oct 27 Short to "Too Many Smart Home Apps? One-App Setup Explained | Northern Virginia" and Oct 28 Short to "Hiring a Smart Home Installer? What to Expect (5 Steps) | Sterling, VA". Google Business Profile live, 2 posts/week.
- Next: real-job + city Shorts first; TikTok POV hooks; giveaway needs sharing in local Facebook groups; no more long text-only reviews.
- Privacy rule: never write customer names, emails or addresses into this repo (it may be public). Keep them in Gmail only.

## Job of the week, Mon Nov 2 (already done; don't make another one)
Reston, VA: 2 motion lights replaced with Ring Floodlight Cam Pro (2nd Gen, wired). One covers the deck and sunroom, the other the backyard and hot tub. Photos are in `video/weekly/photos/job3_reston_*`. Video: `video/weekly/2026-11-01_job-reston-floodlight-cams_short.mp4`.
- Scheduled:
  - YouTube Short Mon Nov 2, 4 PM
  - TikTok Mon Nov 2, 6 PM
  - Facebook Reel Thu Nov 5, 6:30 PM
  - Google Business Profile post Mon Nov 2

## Weekly review Oct 26 – Nov 1 (trends)
- **YouTube:** about 595 views (Oct 26–30; Oct 31–Nov 1 data not in yet) vs 1,045 the week before. Subscribers flat at 5.
  - Top: "Ring Doorbell Missing Motion? 6 Fixes" Short, 138 views.
  - Bottom: the same topic as a long 16:9 video, 6 views. "Where to Mount Security Cameras" Short, 1 view. Wi-Fi Short, 4 views.
- **Facebook:** Reel views 578 vs 120 (+380%). Page media views 668 vs 190.
  - Top: "Builders/agents partner" Reel (223) and "Why does an electrical engineer install doorbells?" (179). People and story posts beat tips.
  - Bottom: Halloween (3), giveaway reminder (3), Reolink setups (6), perfume store (5).
  - Followers flat at 9.
- **TikTok:** about 622 views vs 1,361. Top: real Arlington job (108), thermostat checks (107), Elite 180 (104). Weak: AI "POV" camera clip (11), "How we work" (11). Followers 3 → 5.
- **LinkedIn:** impressions 51 vs 18, followers 2 → 4.
- **Leads in comments:** none. **Giveaway entries:** 0 so far, ends Nov 11.
- **Changes applied:**
  1. Moved "Meet the founder" from Nov 19 to Wed Nov 4, 6:30 PM (Facebook + LinkedIn), because founder and story posts win on Facebook.
  2. Added the Reston real job (YouTube Short, TikTok, Facebook Reel, Google Business Profile).
- **Rules from now on:**
  - On the NovaProHome channel, Thursday tips are **Short-first**. Make a long 16:9 video only when it's real job footage or a review (long how-tos keep getting under 10 views).
  - Each week, at least 1 Facebook post about Meddy or the people side (founder story, partners, behind the scenes).
  - Giveaway: Meddy must share it in local Facebook and Nextdoor groups. Our own posts got 0 entries.

### Job of the week (Nov 4): Chantilly, VA
Old NuTone intercom speaker replaced with a Ring video doorbell on the brick, reusing the existing low-voltage doorbell wires. Photos: `video/weekly/photos/job4_chantilly_*`. Short: `video/weekly/2026-11-04_job-chantilly-intercom-doorbell_short.mp4` ("Smart Home Fixes #2"; mesh Wi-Fi Short Nov 4 is #1, other session numbers the rest).

### Job (Nov 7): Ashburn, VA, full-home security
5 cameras, a Ring video doorbell and a home alarm with 16 sensors. Photos: `video/weekly/photos/job5_ashburn_*`, from the Drive folder "Nova Pro Home - Video Inbox". Homeowner faces (IMG_8431, IMG_8436) were left out. The new floodlight wiring diagram is `video/weekly/diagrams/wiring_floodlight.png` (`make_wiring.py floodlight`). Short: `video/weekly/2026-11-07_job-ashburn-full-home-security_short.mp4`.

## Weekly review Nov 2–8 vs Oct 26–Nov 1 (run Nov 9)
- Facebook Reel views 777 vs 608 (+28%). Top: "Porch pirates already have their holiday list" 230, "Clocks fell back. Your Wi-Fi fell behind years ago" 229, "Nobody expects the alarm to fix the Wi-Fi" 121, founder "Plot twist" 79. Bottom: thermostat 3-checks 4, weekend poll 4, "Mom calling" 11. **Hook-first topical posts (season/trend) win by roughly 20x over generic tips.**
- YouTube views 322 vs 760, but Nov 7–8 data hadn't come in yet. Top Short: Reston floodlight 97. Subscribers 5 → 6.
- TikTok: Chantilly intercom → Ring 114 views (best of the week), mesh 40, Reston 27. Followers 4 → 7.
- LinkedIn impressions 39 vs 51, followers 4 → 9.
- Leads (Gmail): Ed C. (Yale lock, a friend referral, Nov 19 offered), Eli K. (Google search, Springfield walkthrough Nov 17); the commercial Ring quote was lost to a 15% discount. Giveaway entries can't be counted through Metricool; Meddy checks the comments before the Nov 12 drawing.
- Changes applied: (1) Facebook/LinkedIn posts Nov 9–15 now have short captions, with the link and phone moved to the first comment (Gemini review). (2) Veterans Day post is just the thank-you; the giveaway reminder moved to the first comment. (3) Smart Home Fixes #3 scheduled: YouTube 4:30 PM, TikTok 6 PM, Facebook 6:30 PM Nov 9. (4) Next week: more seasonal/porch/holiday angles (packages, early dark, freeze), with Wi-Fi as a recurring winner.

## Nov 11: more activity (Meddy: "we need more activities")
- Reused the 11 finished Facebook Reels for Nov 14-25 (winter prep, which device first, EV panel check, guest lock codes, meet the founder, camera privacy, Vienna ecobee, Black Friday advice, agent closing gift, Thanksgiving travel, thank you) as YouTube Shorts (4:30 PM) and TikToks (6:00 PM). 22 new posts. New problem-first titles; no phone number in YouTube text; EV one flagged AI-generated (AI b-roll).
- YouTube and TikTok now post daily Nov 13-25 (was 2 posts in that window). Facebook/LinkedIn unchanged (max 1-2 a day).
- Media pinned to commit 4adab5e.

## Weekly review Nov 16-22 (run Nov 23)
- Followers: NovaProHome YouTube 6 -> 8, Facebook 11, TikTok 7 -> 6, LinkedIn 9 -> 12. Run It With AI 2 (flat).
- YouTube Shorts top: "Why an Electrical Engineer Installs Your Doorbell" 557 views (best ever), "20-Second Reset" 174, Vienna thermostat 80. Most others 40-60.
- TikTok top: EV panel check 102, guest lock codes 81, camera privacy 73. Founder video only 5 on TikTok.
- Facebook Reels fell to 5-30 views each (older pre-made reels with long captions). Hook-first new videos did 120-230 in earlier weeks.
- Leads: 1 Ring installer referral (doorbell), replied. No sales questions in comments.
- Changes: Smart Home Fixes #4 (Nov 21-22) and #5 guest Wi-Fi (YouTube/TikTok Nov 24 7 PM, Facebook Nov 25 6:30 PM) scheduled, AI-labeled. YouTube + TikTok filled Nov 27 (Black Friday buyers) and Nov 28 (Small Business Saturday). Run It With AI lesson 5 Nov 21, Shorts Nov 22 and 24.
- Next: more founder-style Shorts; ask Meddy for a 15-second phone clip on camera.
- Amazon Professional Services provider applications: still "temporarily closed" (checked Nov 23).

## Nov 30: Meddy said "Go" to the recommendation
- Run It With AI weekly production paused (scheduled task disabled). The 2 Shorts for Dec 1-2 still post. Effort moves to NovaProHome.
- New founder-style Short (the format that got 557 views): "The First Thing I Check on Every Doorbell Job" (weak transformer signs; Ring specs: Wired 10-24 VAC, Plus/Pro/4K Pro 16-24 VAC). YouTube Dec 1 4:30 PM, TikTok Dec 1 6 PM, Facebook Reel Dec 2 noon.

## Weekly review: Nov 23–29 (vs Nov 16–22)
- YouTube Shorts views (posted that week): 262 vs 988 (425 without the 563-view founder Short). Subs 8 (flat).
- Facebook post/reel reach total: 572 vs 393. Top: Guest Wi-Fi reel 205, Black Friday "don't open the box" 189. Bottom: Small Business Saturday 13, gratitude 17. Followers 11 (flat).
- TikTok views: 265 vs 503. Top: Guest Wi-Fi 75, closing gift 71. Bottom: Thanksgiving travel 21. Followers 7.
- LinkedIn followers 13 (flat; up from 9 two weeks ago).
- Leads in comments: none (only our own pinned questions).
- Trend: generic holiday/gratitude posts are the weakest everywhere. Practical "fix/check this" tips and the founder angle win.
- Changes applied: founder transformer Short scheduled (YT Dec 1 4:30 PM, TikTok Dec 1 6 PM, FB+LinkedIn Dec 2 noon); Cyber Monday FB posts (Nov 30, Dec 3) cut to 2-line captions with a question, link and phone moved to the first comment; no more pure holiday/gratitude posts. Next week: one founder-style Short plus tip #6 (Ring doorbell without drilling).
- Smart Home Fixes #6 "Package Drop Plan" (from the motion-graphics session, commit d467ac4, AI-labeled): YouTube Thu Dec 3 7:05 PM, FB Reel Fri Dec 4 noon, TikTok Fri Dec 4 6 PM. #7 (holiday vacation mode) is planned for Dec 10.

## Dec 2 AI-search check: Short ideas (service + city)
- **Reston small-business cameras**: "Your Shop's Camera Sees the Thief's Hat, Not His Face" — 3 angles every small shop needs (door at face height, register, back door). Title includes "Reston, VA". Goes with the GBP post Dec 5.
- **Loudoun County EV charger**: "Bought the EV? Check This Box Before the Charger" — panel capacity, 240V dedicated circuit, permit. Title includes "Loudoun County". Goes with the GBP post Dec 8. Target week of Dec 7.

## Dec 3: Real-jobs Short from the Dec 2 Aldie + Arlington installs
- Photos: 14 product-only crops from Meddy's Drive, each re-checked. Saved as `video/weekly/photos/dec2_*.jpg` with EXIF/GPS removed. Extra fixes:
  - `spotlight_soffit`: window corner cropped out.
  - `box_keypad`: paper and arm at the left edge cropped out.
  - `chime_wired`: handwritten sticker blurred.
- The Drive file "18-retrofit-kit-wired" is the doorbell chime, not the alarm panel. The Short labels it "chime wiring".
- Short (42 s, real photos, no AI): `video/social/reels/2026-12-04_two-ring-jobs-aldie-arlington.mp4`.
- Scheduled in Metricool:
  - YouTube: Fri Dec 5, 4:30 PM (452667639).
  - Facebook Reel: Sat Dec 6, noon (452667814).
  - LinkedIn: Sat Dec 6, 12:05 PM (452667965).
  - TikTok: Sat Dec 6, 6 PM (452668160).
  - Google Business Profile post with the retrofit-kit box photo: Sun Dec 7, 10 AM (452668312).

## Weekly review: Nov 30–Dec 6 (vs Nov 23–29)
- YouTube Shorts views (posted that week): 235 vs 262.
  - Transformer Short 139. Real-jobs Aldie/Arlington 81 in 2 days. Smart Home Fixes #6 only 15 (title had no #shorts and ran long). Subs 8 (flat).
- Facebook reach (feed + reels): 49 vs 572. This is the big drop.
  - Only 5 FB posts this week vs 8 last week.
  - Best this week was 21 (transformer reel); last week's best was 206.
  - Cyber Monday feed posts: 4 and 2. Package Drop reel: 7. Real-jobs reel: 15 in 1 day. Followers 11 (flat).
- TikTok views: 290 vs 265.
  - "Still time" 10% off 113, Package Drop 55, transformer 53, Cyber Monday 40, real jobs 29 in 1 day. Followers 6 (down 1).
- LinkedIn: transformer post 18 impressions; real-jobs post not reported yet. Followers 13 (flat).
- Leads in comments: none seen. FB comment counts (1 each) match our own first comments.
- Trend: real jobs and practical "check this" tips beat promos on YouTube. TikTok rewards the offer post. Facebook reach fell with fewer posts and noon reels.
- Changes applied:
  1. Filled the empty week of Dec 7–13 with the two AI-search target Shorts:
     - Reston shop cameras, using real small-business install photos, no AI: YouTube Tue Dec 8 4:30 PM; LinkedIn Wed Dec 9 12:05 PM; TikTok Wed Dec 9 6 PM; FB Reel Wed Dec 9 7 PM.
     - Loudoun EV charger (AI b-roll, labeled): YouTube Fri Dec 11 4:30 PM; TikTok Fri Dec 11 6 PM; FB Reel Sat Dec 12 7 PM.
  2. FB test: reels at 7 PM instead of noon. Compare next week.
  3. Every YouTube Short title now ends with "#shorts" and names the city or county.
  4. Keep 1 real-job Short per week whenever Meddy shares job photos. It is the best lead-quality format.
- Next week: Smart Home Fixes #7 (holiday vacation mode, from the motion-graphics session, around Dec 10). Ask Meddy for the next job photos.
- Smart Home Fixes #7 "The Lived-In Rule" (from the motion-graphics session, commit 3617a31, AI-labeled):
  - YouTube: Thu Dec 10, 7:05 PM (457774719).
  - TikTok: Thu Dec 10, 8 PM (457774778).
  - Facebook Reel: Fri Dec 11, 7 PM (457774831).
- Smart Home Fixes #8 "holiday lights on a timer": approved by Meddy Dec 7 and requested from the motion-graphics session. Planned slots: YouTube Thu Dec 17 7:05 PM, TikTok Thu Dec 17 8 PM, FB Reel Fri Dec 18 7 PM.

## Dec 8: Holiday offers carried over from the website (Meddy's request)
- Offers:
  - "Home for the Holidays": 10% off installation labor, now through Dec 24.
  - "Got a Ring for Christmas?": 10% off installing gifted devices, Dec 26 to Jan 10.
  - Fine print on both: labor only, not valid on equipment. Nothing posts on Dec 25.
- Graphics follow the site's festive look: red/evergreen with lights and snow, and icy blue with snow. Built by `video/tools/make_holiday_promo.py` into `video/social/holiday/`: 1080x1350 cards plus 8 s vertical Shorts. Real graphics, no AI.
- New posts (Metricool):
  - Home for the Holidays:
    - FB post: Dec 8, noon.
    - LinkedIn: Dec 8, 12:05 PM.
    - TikTok: Dec 8, 8 PM.
    - YouTube Short: Dec 9, 4:30 PM.
    - GBP: Dec 10, 10 AM.
    - FB last call: Dec 21, 7 PM.
  - Got a Ring for Christmas (all Dec 26):
    - GBP: 10 AM.
    - FB: noon.
    - LinkedIn: 12:05 PM.
    - YouTube Short: 4:30 PM.
    - TikTok: 6 PM.
- Added a "🎄 10% off installation labor through Dec 24 (labor only)" line to all 11 posts already scheduled for Dec 8–12. It went in the FB first comment, the YouTube description (no phone), the TikTok caption, the LinkedIn text and the GBP text.
- Smart Home Fixes #8 (Dec 17–18): mention the Home for the Holidays offer in its captions when it is scheduled.

## Weekly review: Dec 7–13 (vs Nov 30–Dec 6)

**Numbers**
- YouTube Shorts views: 187 vs 235. Reston shop cameras 150, Home for the Holidays offer 33, Smart Home Fixes #7 4 (only 2 days live).
- Facebook: Reels 46 (Fixes #7 at 7 PM: 32, Reston at 7 PM: 14), feed posts 11 (doorbell job 7, offer 4). Total 57 vs 49.
- TikTok views: 313 vs 290. Reston 95, Fixes #7 88, doorbell job photos 87, offer 43.
- LinkedIn: Metricool returned no impression numbers this week.
- Followers: YouTube 8 (flat), Facebook 12 (+1), TikTok 7 (+1), LinkedIn 17 (+2 since Dec 6).
- Leads: none seen. Facebook offer post (Dec 8) had 1 comment; Meddy to check it in the Page inbox.

**What we learned**
- A specific problem in the title ("camera sees the hat, not the face") beat a plain offer 4-to-1 on YouTube and 2-to-1 on TikTok. Offers ride inside problem videos; they don't lead.
- 7 PM Facebook Reels: 32 and 14, against last week's best of 21. Keep 7 PM.
- Real-job photo posts hold their own on TikTok (87 views), so keep them going.

**Fixes applied (Dec 14)**
1. The EV charger Short never published on Dec 11–12: the posts were saved as drafts. Rescheduled live for Tue Dec 15: YouTube 4:30 PM, TikTok 6 PM, Facebook Reel 7 PM.
2. Added the holiday offer line to the job-photo posts for Dec 14, 16, 19, 21 and 23 (Facebook/LinkedIn/TikTok and GBP). Dec 21 says "Last days"; Dec 23 says "Ends tomorrow".
3. Moved the Dec 26 garage-opener post to Dec 28 so Dec 26 belongs to "Got a Ring for Christmas".
4. Smart Home Fixes #8 (Dec 17/18) should use a problem-first title, not a sale title.
5. New check: every weekly review now looks for posts stuck as Draft or Pending after their publish time.

### Smart Home Fixes #8: scheduled (Dec 14)
- Video: commit 3ff6d03174c82b874ce812ecd7937d0101b8ef7c, youtube/shorts/holiday-lights-timer/holiday-lights-timer.mp4 (28.4 s, AI-labeled).
- YouTube Thu Dec 17 7:05 PM (468009530): "Stop Unplugging the Tree Every Night | Smart Home Fixes #8 #shorts"
- TikTok Thu Dec 17 8 PM (468010015).
- Facebook Reel Fri Dec 18 7 PM (468011483); link and offer in the first comment.
- All three carry the holiday 10% labor offer. No phone number on YouTube.
