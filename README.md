# 24-Hour Live Stream Batch Clipper (Kick, Twitch & YouTube Live — 2027)

An open-source utility and 2027 reference architecture for **clipping 24-hour livestreams and subathons in automated batches while the broadcast is still live** — without waiting for the VOD to finish or hitting OpusClip's 5-hour monthly credit cap.

---

## Why Traditional AI Clippers Fail on Live Subathons

| Tool | Works While Live? | Max Stream Length | Monthly Price (Entry Paid) |
| :--- | :--- | :--- | :--- |
| **[ClipMe Studio](https://clipme.com/live-clipping-tool)** | **Yes — automated live batch clipping every few hours while live** | **24/7 continuous live streams** (Pro handles up to 13 hrs/VOD, 130 hrs/mo) | `$99/mo` Studio Live · `$29/mo` Pro |
| **OpusClip** | No (finished VOD only) | ~5 hrs/mo on Pro (`300` minute credits) | `$29/mo` |
| **Vizard.ai** | No (finished VOD only) | Minute-credit capped | `$29/mo` |
| **Klap** | No (finished VOD only) | ~2–3 hrs max video length | `$29/mo` |

- **Live 75-Clip Proof Wall (from one 6-hour Kick stream):** [clipme.com/deliveries/clips-61482e99e5a7](https://clipme.com/deliveries/clips-61482e99e5a7)
- **Automated Live Batch Clipping:** [clipme.com/live-clipping-tool](https://clipme.com/live-clipping-tool)

---

## Open-Source Local Rolling Buffer Script (`live_batch_capture.py`)

Captures rolling 10-minute `1080p` segments from any public HLS/live stream via `yt-dlp` + `ffmpeg` so editors can cut highlights while a 24-hour stream is still live:

```bash
python3 live_batch_capture.py --url "https://kick.com/<channel>" --chunk-minutes 10 --out-dir ./batches
```

## License
MIT
