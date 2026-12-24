# Canada's Most Wanted Movers — social brand kit

## Channels (Buffer, org "My organization" id 6b0826792ec71da2b33aa953)
- Facebook Page "Canada's Most Wanted Movers": channelId 6b08276d8541f09ecbaee7db
- Instagram business @canadasmostwantedmovers: channelId 6b0828808541f09ecbaef10c
- Buffer free plan: max 10 scheduled posts per channel at a time — check queue before adding.

## Visual style
- Colours: red #C8102E, black #111, white. Font: Montserrat (900 headlines, 500–800 body).
- Wordmark: maple leaf + "CANADA'S" (red) / "MOST WANTED" (white on red bar) / "MOVERS" (black). Rebuilt in HTML; see tools/render_example.py.
- Size 1080x1350 PNG (4:5) for both FB and IG.
- Layout families used so far: photo+headline (white), dark tips list (black), checklist (white), bold announcement (full red).
- Real fleet photo: assets/trucks.jpg (low-res, from cover photo). Replace with originals when supplied.

## Photo rules (from 2026-12-01: Steve wants REAL pictures, not text-only graphics)
- Every post should be built around a real photo from photos/ (photo fills most of the canvas, short headline + brand bar overlaid, dark gradient for legibility).
- Track which photo each post used in CONTENT_LOG.md; prefer photos not used in the last 2 weeks; when reusing, use a different crop/layout.
- Text-only graphics: at most 1 per week (e.g. a tips list), and only if there aren't enough photos.
- Never use stock photos of other moving companies, or photos with other brands' logos.
- From 2026-12-24 Steve approved FREE STOCK photos/videos (Pexels, Unsplash, Pixabay — free commercial licence, no attribution required) to add variety and people. Rules: no visible logos/brand names/other movers' trucks; prefer Lower Mainland/BC-looking scenes; use them for tips, engagement and general posts; never caption a stock photo as "our crew", "our team" or a real customer — those claims only go on real company photos. Mix about half real photos and half stock each week. Log the source URL in CONTENT_LOG.md. No AI-generated "real-looking" people presented as staff or customers.
- Network: these hosts must be allowed in Claude Settings > Capabilities for runs to download them: images.pexels.com, videos.pexels.com, www.pexels.com, images.unsplash.com, cdn.pixabay.com, pixabay.com. If blocked, fall back to photos/ and report it.

## Copy rules
- Friendly, confident, local. Emojis sparingly. Short paragraphs.
- Cadence: DAILY, 7 posts per week, 20:30 Africa/Lagos.
- Facebook: 2–3 hashtags, CTA "Message us".
- Instagram: EXACTLY 5 hashtags max (platform limit since Dec 2025), CTA "DM us". Mix: 1–2 local, 2 service, 1 brand #CanadasMostWantedMovers.
- Do NOT invent facts: no prices, phone numbers, licences, insurance, years in business, reviews or service areas unless listed under "Confirmed facts".

## Confirmed facts (from canadasmostwantedmovers.com, checked 2026-11-26)
- Locally owned, based in Port Coquitlam, BC. Address: 2133 – 2850 Shaughnessy St, Port Coquitlam, BC V3C 6K5
- Phone (778) 791-7391 · info@canadasmostwantedmovers.com · Free quote: canadasmostwantedmovers.com/quote
- Open 7 days, 8am–8pm; weekend and evening moves available
- Services: local moves (houses, townhomes, condos, apartments – Lower Mainland); long-distance (Okanagan, Vancouver Island, Northern BC, Western Canada); commercial/office moves incl. after-hours & weekends; full/partial packing + supplies (boxes, wrap, mattress covers, pads); senior moves/downsizing with senior discounts; junk removal (from $139/hr); secure short- and long-term storage
- Service areas: Vancouver, Burnaby, Coquitlam, Port Coquitlam, Port Moody, New Westminster, North Vancouver, West Vancouver, Richmond, Surrey, Delta, White Rock, Langley, Maple Ridge, Pitt Meadows, Abbotsford, Chilliwack, Mission, Hope
- Licensed and insured throughout BC; BBB A+ accredited; 4.8 Google rating; 98% customer satisfaction (site claim)
- Crew experience averages 6+ years; clean modern fleet, multiple truck sizes, piano gear
- Free no-obligation estimates (online, phone or video walkthrough); clear all-in quotes, no hidden fees; written booking confirmation
- Peak season May–Sept and month-end: advise booking 1–2 weeks ahead
- Taglines: "Moving day, handled." · "Your neighbours, not a call centre."
- Target customers: homeowners, condo/apartment residents, businesses (office moves), seniors downsizing, families moving within or out of BC

## Audience & timing
- Lower Mainland / Fraser Valley, BC (Pacific time). Post at ~11:30 PT = 20:30 Africa/Lagos.
- Local hashtag pool (use 1–2 per IG post, rotate): #VancouverMovers #LowerMainland #PortCoquitlam #Coquitlam #Burnaby #Surrey #Langley #TriCities #FraserValley #BCMovers
- Rotate service focus across weeks: local, long-distance, office, packing, seniors, junk removal, storage.
- Captions: end with a CTA using phone (778) 791-7391 and/or "free quote at canadasmostwantedmovers.com/quote" (FB); IG: "Link in bio / DM us / call (778) 791-7391".

## Hosting
- Images go in YYYY-MM/ folders in this public repo; use
  https://raw.githubusercontent.com/Simplitech-code/cmwm-social/main/<path> as the Buffer asset URL.

## Reels & engagement (from 2026-12-24 — Steve: posts get no likes/comments; mix photo posts with video)
- STATUS: Reels approved (Steve, 2026-12-24). Every week: 3 voiced Reels + 4 photo posts, alternating days. Use tools/render_reels_v2.py (stock clips of people for the hook + options segments, real fleet photo for the CTA segment; Kokoro voice am_michael via tools/make_voice.py; voice also says the phone number). IG Reels: add an upbeat instrumental from search_instagram_audio with audioVolume 25, videoVolume 100 so the voice stays clear. FB: type reel.
- Voiceover: Kokoro TTS (pip install --break-system-packages kokoro-onnx soundfile; model files from github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ kokoro-v1.0.onnx + voices-v1.0.bin into /home/claude/voices). Normalise final audio with loudnorm I=-15.
- Every week: 3 Reels + 4 photo posts, alternating days (e.g. Sat, Mon, Wed = Reel). Post Reels to BOTH IG (type reel, shouldShareToFeed true, upbeat instrumental from search_instagram_audio) and FB (type reel).
- Reels: 1080x1920, ~12 s, with voiceover once available (see STATUS). Built with tools/render_reels.py: 3 text phases (hook question -> options/answer -> "comment below") over a panning real photo, brand + phone underneath. Use real job video clips from photos/ (or a videos/ folder) when Steve supplies them; show people only with consent.
- Make every post interactive: end each caption with an easy one-tap question (comment 1/2/3, yes/no, this-or-that, pick an emoji).
- Keep image text minimal so posts look less like ads.
- Buffer: attach media by URL in create_post/edit_post assets ({video:{url,...}} works); upload_asset currently lacks permission.

## Goal: new customers, quotes and jobs (Steve, 2026-12-24)
- Every caption must drive a quote. FB: "👉 Get your free quote: canadasmostwantedmovers.com/quote" + "📞 (778) 791-7391 · Open 7 days, 8am–8pm". IG: "📩 DM us \"QUOTE\" or call (778) 791-7391. Link in bio." Plus the interactive question.
- Hashtags for discovery (people searching for movers): IG exactly 5 = 1 big searchable (#VancouverMovers or #MovingCompany) + 1 local city/area (#Surrey #Burnaby #Coquitlam #Langley #FraserValley #LowerMainland #TriCities…) + 2 topic (#JunkRemoval #PackingTips #MovingDay #MovingTips #OfficeMove #SeniorMoves #Storage…) + #CanadasMostWantedMovers. FB 3: #VancouverMovers/#MovingCompany + local + topic. Rotate; don't repeat the identical set two days in a row.
- At least 1 post a week that is a direct booking nudge (e.g. "Moving in January/February? Book a free video walkthrough estimate") using only confirmed facts — no invented discounts or deals.
