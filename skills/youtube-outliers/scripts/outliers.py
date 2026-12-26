#!/usr/bin/env python3
"""Rank YouTube videos by how far they beat their own channel's usual views.

  outliers.py channel @handle [@handle ...]   recent uploads of channels you name (about 3 of the 10,000 daily quota units each)
  outliers.py search "morning routine"        videos on a subject, each against its own channel (100 searches a day)
  outliers.py csv videos.csv                  a list you already have: title,views[,channel,url,published,seconds]

channel and search need YOUTUBE_API_KEY, a free key for the YouTube Data API v3. csv needs nothing.
Only the Python standard library is used. Output is JSON, best first.
"""
import argparse
import csv
import json
import os
import re
import statistics
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

API = "https://www.googleapis.com/youtube/v3/"
MIN_PEERS = 5


def call(endpoint, **params):
    key = os.environ.get("YOUTUBE_API_KEY")
    if not key:
        sys.exit("YOUTUBE_API_KEY is not set. See SKILL.md for how to get a free key, or use the csv command.")
    request = urllib.request.Request(API + endpoint + "?" + urllib.parse.urlencode(params), headers={"X-Goog-Api-Key": key})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        body = json.loads(error.read() or b"{}")
        sys.exit(f"YouTube answered {error.code}: {body.get('error', {}).get('message', error.reason)}")
    except urllib.error.URLError as error:
        sys.exit(f"Could not reach YouTube: {error.reason}")


def seconds(duration):
    match = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", duration or "")
    days, hours, minutes, secs = (int(part or 0) for part in match.groups()) if match else (0, 0, 0, 0)
    return days * 86400 + hours * 3600 + minutes * 60 + secs


def videos(ids):
    rows = []
    for start in range(0, len(ids), 50):
        for item in call("videos", part="snippet,contentDetails,statistics", id=",".join(ids[start:start + 50]))["items"]:
            if "viewCount" not in item["statistics"]:
                continue
            rows.append({
                "title": item["snippet"]["title"],
                "views": int(item["statistics"]["viewCount"]),
                "channel": item["snippet"]["channelTitle"],
                "channelId": item["snippet"]["channelId"],
                "url": "https://www.youtube.com/watch?v=" + item["id"],
                "published": item["snippet"]["publishedAt"][:10],
                "seconds": seconds(item["contentDetails"].get("duration")),
            })
    return rows


def uploads(channel_id, count):
    # A channel's uploads playlist has the channel's id with UU in place of UC.
    page = call("playlistItems", part="contentDetails", playlistId="UU" + channel_id[2:], maxResults=min(count, 50))
    return videos([item["contentDetails"]["videoId"] for item in page["items"]])


def channel_id(name):
    match = re.search(r"UC[\w-]{22}", name)
    if match:
        return match.group()
    handle = re.search(r"@[^/?\s]+", name)
    found = call("channels", part="id", forHandle=handle.group() if handle else "@" + name).get("items")
    if not found:
        sys.exit(f"No channel found for {name}. Use its @handle or its channel link.")
    return found[0]["id"]


def comparable(row, args):
    """Shorts and long videos get different views, and a new video is still collecting its own."""
    length = row.get("seconds")
    if length and (length <= 180) != args.shorts:
        return False
    published = row.get("published")
    if published and args.min_age:
        return published <= (datetime.now(timezone.utc) - timedelta(days=args.min_age)).date().isoformat()
    return True


def csv_views(text):
    """Reads 48213, "48,213", "1.2M" and "12K views"."""
    match = re.fullmatch(r"([\d.,\s]+)([KMB]?)(?:\s*views?)?", text, re.IGNORECASE)
    if not match:
        raise ValueError
    number, unit = match.group(1).strip(), match.group(2).upper()
    if unit:
        return round(float(number.replace(",", ".")) * {"K": 1_000, "M": 1_000_000, "B": 1_000_000_000}[unit])
    if not re.fullmatch(r"\d+|\d{1,3}([,. ]\d{3})+", number):
        raise ValueError
    return int(re.sub(r"\D", "", number))


def csv_seconds(text):
    """Reads 631, "10:31" and "1:02:03"."""
    total = 0
    for part in text.split(":"):
        total = total * 60 + int(part)
    return total


def csv_date(text):
    datetime.strptime(text, "%Y-%m-%d")
    if len(text) != 10:
        raise ValueError
    return text


def cell(row, line, column, read, example):
    text = row.get(column, "")
    if not text and column != "views":
        return None
    try:
        return read(text)
    except ValueError:
        sys.exit(f"Row {line}: can't read {column} \"{text}\". Write it like {example}.")


def channel_key(row):
    return row.get("channelId") or row["channel"]


def rank(rows, peers_by_channel, args):
    ranked, alone = [], 0
    for row in rows:
        peers = [p["views"] for p in peers_by_channel.get(channel_key(row), []) if (p["url"] or p["title"]) != (row["url"] or row["title"])]
        if len(peers) < MIN_PEERS:
            alone += 1
            continue
        usual = statistics.median(peers)
        if not usual:
            continue
        ranked.append({**{k: v for k, v in row.items() if k != "channelId"}, "usualViews": round(usual), "timesUsual": round(row["views"] / usual, 1), "comparedWith": len(peers)})
    if alone and ranked:
        print(f"Left out {alone} with fewer than {MIN_PEERS} others to compare with.", file=sys.stderr)
    ranked.sort(key=lambda row: row["timesUsual"], reverse=True)
    return ranked[:args.top]


def group(rows):
    channels = {}
    for row in rows:
        channels.setdefault(channel_key(row), []).append(row)
    return channels


def from_channels(args):
    with ThreadPoolExecutor(6) as pool:
        ids = list(pool.map(channel_id, args.names))
        rows = [row for batch in pool.map(lambda i: uploads(i, args.uploads), ids) for row in batch if comparable(row, args)]
    return rank(rows, group(rows), args)


def from_search(args):
    page = call("search", part="id", type="video", q=args.query, maxResults=args.results, videoDuration="short" if args.shorts else "any")
    found = [row for row in videos([item["id"]["videoId"] for item in page["items"]]) if comparable(row, args)]
    with ThreadPoolExecutor(6) as pool:
        batches = pool.map(lambda i: uploads(i, args.uploads), {row["channelId"] for row in found})
        peers = group(row for batch in batches for row in batch if comparable(row, args))
    return rank(found, peers, args)


def from_csv(args):
    with open(args.file, newline="", encoding="utf-8-sig") as handle:
        rows = [{key.strip().lower(): (value or "").strip() for key, value in row.items() if key} for row in csv.DictReader(handle)]
    if not rows or not {"title", "views"} <= rows[0].keys():
        sys.exit("The file needs a header row with at least title and views, and a row for each video.")
    rows = [{
        "title": row["title"],
        "views": cell(row, line, "views", csv_views, "48213 or 1.2M"),
        "channel": row.get("channel", ""),
        "url": row.get("url", ""),
        "published": cell(row, line, "published", csv_date, "2026-12-25"),
        "seconds": cell(row, line, "seconds", csv_seconds, "631 or 10:31"),
    } for line, row in enumerate(rows, 1)]
    rows = [row for row in rows if comparable(row, args)]
    return rank(rows, group(rows), args)


def main():
    options = argparse.ArgumentParser(add_help=False)
    options.add_argument("--top", type=int, default=15, help="how many to print")
    options.add_argument("--shorts", action="store_true", help="compare videos of 3 minutes or less instead of longer ones")
    options.add_argument("--min-age", type=int, default=7, help="leave out videos newer than this many days")
    fetched = argparse.ArgumentParser(add_help=False)
    fetched.add_argument("--uploads", type=int, default=50, help="recent uploads to compare with, 50 at most")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(required=True)
    channel = commands.add_parser("channel", parents=[options, fetched])
    channel.add_argument("names", nargs="+")
    channel.set_defaults(run=from_channels)
    search = commands.add_parser("search", parents=[options, fetched])
    search.add_argument("query")
    search.add_argument("--results", type=int, default=25, help="search results to check, 50 at most")
    search.set_defaults(run=from_search)
    table = commands.add_parser("csv", parents=[options])
    table.add_argument("file")
    table.set_defaults(run=from_csv)
    args = parser.parse_args()
    found = args.run(args)
    if not found:
        print(f"Nothing to rank: a video needs {MIN_PEERS} others of the same length and channel to compare with.", file=sys.stderr)
    print(json.dumps(found, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
