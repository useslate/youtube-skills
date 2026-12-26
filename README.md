# YouTube skills for Claude Code and Codex

Six skills that help your agent with the jobs around a YouTube video: choosing the idea, the title and thumbnail, the first 30 seconds, the script, the shots, and what to learn from the retention graph afterwards.

Free, MIT licensed, no account. They work from what you give your agent: a script, a transcript, a screenshot. The outlier skill also needs Python 3.9 or later, and a free YouTube API key or a list of videos you paste.

## Install

In the terminal, with Node installed:

```sh
npx skills add useslate/youtube-skills --global --agent claude-code --agent codex
```

Or as a plugin, inside Claude Code:

```text
/plugin marketplace add useslate/youtube-skills
/plugin install youtube-skills@useslate
```

## The skills

| Skill | Ask for it like this | What you get |
|---|---|---|
| [youtube-outliers](skills/youtube-outliers/SKILL.md) | "What's working for channels like mine?" | Videos ranked by how far they beat their own channel's usual views, why, and three to five ideas you could make |
| [youtube-titles-thumbnails](skills/youtube-titles-thumbnails/SKILL.md) | "I need a title and thumbnail for this script" | Three title and thumbnail pairs, each tied to the moment in the video that delivers it |
| [youtube-hook](skills/youtube-hook/SKILL.md) | "People leave in the first minute. Fix the intro." | Two or three openings built from what's already in your video |
| [youtube-script](skills/youtube-script/SKILL.md) | "Draft this in my voice" | A script written from transcripts of your own videos, with a note wherever a fact is missing |
| [youtube-shot-list](skills/youtube-shot-list/SKILL.md) | "What do I film for this?" | Shots you can get on your own, grouped by place and setup |
| [youtube-retention](skills/youtube-retention/SKILL.md) | "Why did people stop watching?" | The lines where viewers left, the likeliest reasons, and at most three changes for next time |

You don't have to name a skill. Your agent picks one from what you ask.

## Working through one video

1. "Find outliers from @channel1, @channel2 and @channel3, and give me ideas I could make." The first time, your agent tells you how to get the free YouTube key.
2. "Write title and thumbnail pairs for the second idea."
3. "Here are transcripts of my last three videos. Draft the script in my voice."
4. "Write me three openings for it."
5. "Make the shot list. I film alone, in a small flat, on a phone."
6. A week after it's up: "Here's a screenshot of the retention graph and the transcript with times, plus the graphs of two other videos. What do I change next time?"

## What they won't do

- Promise views, or score a title out of 100.
- Invent facts, results or stories about you. Anything missing is left as a question.
- Send your work to us. They are text files your agent reads, plus one small Python script that talks only to YouTube's official API, with your own key. What you show your agent goes to the company that runs it, as always.

## Who makes this

[Slate for YouTube](https://useslate.app), which takes a YouTube video from the idea to the finished edit. These skills work without it. If you want your agent to remember your channel, search your old footage and hand a cut to Final Cut Pro or Premiere, that's the [Slate CLI](https://github.com/useslate/slate-cli), which needs a paid account.

Found a skill giving bad advice? Open an issue with what you asked and what it said.

## License

[MIT](LICENSE)
