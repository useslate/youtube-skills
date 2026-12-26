<p align="center">
  <img src="assets/hero.jpg" width="100%" alt="YouTube Skills. Six mannequins finish a giant red sign that spells the name, each with the tool of their job: a magnifying glass, a picture frame, a stopwatch, a typewriter, a film camera and headphones.">
</p>

<h1 align="center">YouTube skills for Claude Code and Codex</h1>

<p align="center">
  <b>Six free skills that help your agent find the idea, write the title, fix the intro, draft the script, plan the shoot and see where people left.</b>
</p>

<p align="center">
  <a href="#the-team"><img alt="6 skills" src="https://img.shields.io/badge/skills-6-ffc21a?style=for-the-badge&labelColor=0e0c0b"></a>
  <a href="#install"><img alt="Works with Claude Code" src="https://img.shields.io/badge/Claude_Code-works-ffc21a?style=for-the-badge&labelColor=0e0c0b"></a>
  <a href="#install"><img alt="Works with Codex" src="https://img.shields.io/badge/Codex-works-ffc21a?style=for-the-badge&labelColor=0e0c0b"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-ffc21a?style=for-the-badge&labelColor=0e0c0b"></a>
</p>

## Install

In the terminal, with Node installed:

```sh
npx skills add useslate/youtube-skills --global --agent claude-code --agent codex
```

Then open your agent and say what you want:

```text
Here's my title and my script. The intro is slow. Fix it.
```

You don't have to name a skill. Your agent picks one from what you ask. Five of the six work right away. Finding ideas also needs Python 3.9 or later and a free YouTube API key, and your agent tells you how to get one.

<details>
<summary>Install as a Claude Code plugin instead</summary>

```text
/plugin marketplace add useslate/youtube-skills
/plugin install youtube-skills@useslate
```

</details>

## The team

The words on these cards came out of the skills, shortened to fit. The first is a real YouTube search. For the other five we invented a creator, Maya, and a video where she locks her phone in a jar for 30 days.

### 1. Find the idea

<img src="assets/outliers.jpg" width="100%" alt="221.7 times the channel's usual views: 1,015,920 views for Easton Simpson. The channel usually gets 4,582.">

> **"Find videos about 30 days without a phone that blew up."**

You get videos ranked by how far they beat their own channel's usual views, a best guess at why, and three to five ideas you could make. This one is ["I Did A Dopamine Detox For 30 Days... It Fixed My Brain"](https://www.youtube.com/watch?v=w-vBOi8rmZI), posted in July 2026.

Set the YouTube key before you start your agent, in the same terminal. Without a key, paste a list of at least six videos per channel with their views.

**[youtube-outliers](skills/youtube-outliers/SKILL.md)**

### 2. Write the title and thumbnail

<img src="assets/titles-thumbnails.jpg" width="100%" alt="Before: My 30 Day Digital Detox Experience. After: I locked my phone in a jar and gave away the key, with a thumbnail of the creator hugging a padlocked jar in a dark kitchen.">

> **"I need a title and thumbnail for this."**

You get three titles, each with a thumbnail described in words and the moment in the video that delivers it. You make the picture. We made this one with an image generator, from the skill's description.

**[youtube-titles-thumbnails](skills/youtube-titles-thumbnails/SKILL.md)**

### 3. Fix the first 30 seconds

<img src="assets/hook.jpg" width="100%" alt="Before: Hey everyone, welcome back to the channel. If you're new here, my name's Maya. After: This is me on day four, at two in the morning, holding a jar. My phone's in it.">

> **"The intro is slow. Fix it."**

You get two or three openings built from what's already in your script or transcript.

**[youtube-hook](skills/youtube-hook/SKILL.md)**

### 4. Write the script in your voice

<img src="assets/script.jpg" width="100%" alt="Before: There's a lot of research on dopamine and how these apps are built. After: So why a padlock? An app timer just asks you nicely. I pressed ignore. You can't press ignore on a padlock.">

> **"Rewrite this part so it isn't a lecture. Keep my voice."**

You get a draft or a rewrite based on transcripts of your own videos, with a note wherever a fact is missing.

**[youtube-script](skills/youtube-script/SKILL.md)**

### 5. Plan the shoot

<img src="assets/shot-list.jpg" width="100%" alt="A shot list. Table by the window, daylight: your hands put the phone in the jar and click the padlock; the jar alone on the table, phone inside; you tug the padlock and it holds; your thumb swipes down on your empty palm. Then the kitchen, evening, your one lamp.">

> **"What do I film for this? I'm on my own in a small flat."**

You get shots you can film alone, grouped by place, so you move the camera and the lamp as little as possible.

**[youtube-shot-list](skills/youtube-shot-list/SKILL.md)**

### 6. See where people left

<img src="assets/retention.jpg" width="100%" alt="A retention graph. Viewers drop during “In this video I'm going to talk about why I did this” and again during “There's a lot of research on dopamine”. Once day one starts, people stay.">

> **"Why did people stop watching?"**

Give it a screenshot of the graph and the transcript with times. You get the lines where viewers left, the likeliest reasons, and at most three changes for next time.

**[youtube-retention](skills/youtube-retention/SKILL.md)**

## Use them together on one video

1. "Find videos that did far better than usual for `@channel1`, `@channel2` and `@channel3`, and give me ideas I could make."
2. "Write title and thumbnail pairs for the second idea."
3. "Here are transcripts of my last three videos. Draft the script in my voice."
4. "Write me three openings for it."
5. "Make the shot list. I film alone, in a small flat, on a phone."
6. A week after it's up: "Here's a screenshot of the retention graph and the transcript with times, plus the graphs of two other videos. What do I change next time?"

## The rules they follow

- No promised views, and no scoring a title out of 100.
- No invented facts, results or stories about you. They're told to leave anything missing as a question.
- Nothing is sent to us. The skills are text files your agent reads, plus one small Python script that talks only to YouTube's official API, with your own key. What you show your agent goes to the company that runs it, as always.

## Want your agent to edit the video too?

These skills are made by [Slate for YouTube](https://useslate.app) and work without it. The [Slate CLI](https://github.com/useslate/slate-cli) lets your agent remember your channel, search your old footage, cut your video and hand it to Final Cut Pro or Premiere. It needs a Mac and a paid Slate account.

Found a skill giving bad advice? Open an issue with what you asked and what it said.

## License

[MIT](LICENSE)
