---
name: youtube-outliers
description: Find YouTube videos that did far better than their own channel usually does, and work out why, so the creator can choose a next video from what viewers have already picked. Use when someone asks what to make next, what is working in a niche, for outliers or video ideas, or why a competitor's video took off.
---

# YouTube outliers

A video with 200,000 views is a flop on one channel and the best thing another has made. Compare every video with its own channel's usual views (the median of its other recent uploads), never with a raw view count.

## 1. Get the videos

Ask which channels the creator's viewers also watch if you don't know. Five to ten is enough. Channels near the creator's own size say more than giants do.

`scripts/outliers.py` does the arithmetic. It needs Python 3.9 or later and nothing else.

```sh
python3 scripts/outliers.py channel @handle1 @handle2 @handle3
python3 scripts/outliers.py search "meal prep for one"
python3 scripts/outliers.py csv videos.csv
```

`channel` and `search` read YouTube's official API with the creator's own free key, in `YOUTUBE_API_KEY`:

1. Open https://console.cloud.google.com, make a project, and enable **YouTube Data API v3** in APIs & Services > Library.
2. In APIs & Services > Credentials, choose Create credentials > API key, and restrict it to that API.
3. `export YOUTUBE_API_KEY=...` in the terminal, or `$env:YOUTUBE_API_KEY="..."` in PowerShell. An agent that is already running won't see it: the creator sets the key, then starts the agent from that same terminal. The key stays on their computer; never write it into a file you commit or repeat it in chat.

The free quota allows 100 searches a day, and thousands of channels, so name channels when you can.

Without a key, use `csv`: any table with `title` and `views` columns works, plus `url` and `published` when you have them. Add `channel` if there is more than one, or all the videos are measured against a single median, and `seconds` if the list has Shorts in it. The creator can paste a channel's video list and you write the file. Views can stay as YouTube shows them (`1.2M`) and lengths too (`10:31`), but work out a real date (`2026-12-25`) for "3 weeks ago". Rounded views make small differences meaningless. If two channels share a name, give each its own in the `channel` column, or they are counted as one.

Videos of three minutes or less are compared separately, with `--shorts`, because Shorts get different views. The script goes by length only, so on a channel that makes horizontal videos that short, check which ones are really Shorts. Videos under a week old are left out because their views are still coming in; `--min-age 0` keeps them.

## 2. Read the numbers honestly

- `timesUsual` is views divided by the channel's median. Look closely at 3 and above. From 1.5 to 3 may be luck.
- `comparedWith` is how many videos the median rests on. Say so when it is under 10. A video with fewer than five others to compare with is left out, and the script says how many were.
- Check `published`. `search` also finds old videos, and an old hit measured against a channel's recent uploads can look far bigger than it was at the time. Prefer the last year or so.
- One outlier is one video. The same idea beating the median on two or three channels is a pattern.
- Leave out, or say, what explains a spike without the idea: a news event, a famous guest, a giveaway, a paid promotion.

## 3. Work out what carried it

Look at the thumbnail and read the transcript if you can. If you can't, ask the creator to describe the thumbnail and paste the transcript (**Show transcript**, in the video's description). For each outlier write one line for each of these:

- **What the viewer wants** when they click, in their words.
- **What the title and thumbnail each say.** They should be doing different jobs.
- **What is unusual** next to the channel's ordinary uploads. Compare it with two that did about average (`--top 100` prints those too).
- **What this creator could honestly make** from it: their experience, access or results.

If you haven't seen the thumbnail or transcript, say the reason is a guess.

## 4. Give them something to choose from

Three to five video ideas, best first. For each one:

- a working title
- the outliers behind it, with links, views and `timesUsual`
- what the creator brings that the original didn't have
- what would make it fail

Take the want behind a video and leave its title, thumbnail and script alone. An idea that only works by copying them isn't one.
