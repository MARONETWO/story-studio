# Publishing workflow (YouTube first, then other platforms) — written 26 Dec 2026
Facts checked on Google's developer pages: videos.insert has a field status.containsSyntheticMedia (the altered/synthetic declaration; added 30 Oct 2024). Videos uploaded through the API from UNVERIFIED API projects created after 28 July 2020 are restricted to PRIVATE until the project passes a Google audit. So: automatic upload creates a PRIVATE video, and Mohammed taps Publish once in the YouTube app. (Another page said the opposite; treat the restriction as real until proven otherwise.)
## Flow per episode
1. Story approved by Mohammed -> he says yes to the exact paid amount -> video built, critic-checked.
2. Pack made automatically in the film folder: video 9:16 (and 15 s, 30 s cuts), title, description, hashtags, thumbnail text, a line stating AI/altered content.
3. Mohammed says: "Upload <name> to YouTube". Then the Publish workflow (Actions > publish-youtube > Run workflow, approve = YES) uploads it as PRIVATE with containsSyntheticMedia = true, category Comedy. Made for kids: Harbor Hollow = yes, other series are answered per video. The upload is locked unless this exact file passed the whole-episode check.
4. Mohammed opens YouTube Studio / app, checks it, taps Publish. (Only after the API audit could it go public by itself.)
## One-time setup (Mohammed, once, with Claude/Gemini guiding one tap at a time)
Create the channel; in Google Cloud create an OAuth client and obtain a refresh token with the youtube.upload scope; save three GitHub secrets: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN. Never paste them in chat. This step is hard on a phone; the simple fallback is to upload the finished file by hand from the YouTube app (about 2 minutes) and tick the altered/synthetic box.
## Other platforms
Instagram, Facebook, TikTok have their own app-review rules for automatic posting (not yet checked). Until checked, the pack is posted by hand from the phone with the same video, title and tags.
