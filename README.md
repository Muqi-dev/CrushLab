# CrushLab

Free automated hydraulic-press crush ASMR channel.

## System (bilkul free)
- **Generation:** Wan 2.2 TI2V-5B (open source, Apache 2.0, no watermark) on Kaggle free GPU, weekly batch
- **Editing:** GitHub Actions + ffmpeg — crush ASMR sound, titles/captions/hashtags, weekly compilation
- **Posting:** GitHub queue, 2 Shorts/day at US times (22:00 + 06:00 PKT) to YouTube/TikTok/Facebook/Instagram, 1 compilation/week
- SatisfyingLab setup is separate and untouched.

## Format (competitor-proven, 2026-12-27)
- Bulk candy/jelly objects (rainbow jelly, candy piles, jelly worms, eyeballs), not plain single objects
- First frame = press plate just above a heaped colourful object, tight vertical close-up, no text overlay, no intro
- Real crush ASMR sound, no music, no voice
- Title: `[Object] vs Hydraulic Press 🫣😱 #hydraulicpress #crushing #satisfying #asmr` + scale token (150 ton / 500kg)
- Weekly compilation: Top moments VOL n, 8-15 min, ASMR no music

## Status
Setup in progress: accounts + Kaggle test video pending. Posting workflow stays manual until accounts/secrets are connected.

## Self-running (no Muse tokens)
GitHub Actions cron does everything: Sunday weekly-generate triggers Kaggle Wan batch,
daily-post posts queue at 06:00/22:00 PKT, Sunday weekly-compilation builds Top Moments VOL n.
Until secrets exist, every job exits cleanly and waits — nothing breaks, nothing posts.
Add later in Settings > Secrets: KAGGLE_USERNAME, KAGGLE_KEY, YT_*, FB_*, IG_*, BUFFER_TOKEN.
