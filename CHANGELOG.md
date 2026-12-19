# Changelog

Both packages share one version number.

## 0.2.0 — 2026-12-19

- New: `transcript()` (Python, sync and async) / `transcript()` (JS) for `GET /v1/youtube/transcript` — a YouTube video's captions with timestamps, 4 credits. `format="json"` returns `segments` and `full_text`; `text`, `srt` and `vtt` return the file as `content`, with the track's language, kind and the credits taken from the response headers. Typed by format (overloads).
- `YouTubeQuality` adds `1440p` and `2160p` (VP9 in MP4, 25 credits).
- YouTube formats and links carry `codec` (`h264`, `vp9`, `aac`) when the API sends it.
- Platform list and prices in the READMEs and docstrings brought up to date (15 platforms: Reddit, OK.ru and Twitch VODs added).

## 0.1.0 — 2026-10-14

- First release.
