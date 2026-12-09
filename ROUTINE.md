# Daily drafting routine (Claude Code, claude.ai routine)

Schedule: daily 08:00 Asia/Bangkok, after the 06:30 data build. Repository: KorawitJung/thai-scam-alert.

Prompt:

> Read `drafts/brief.md` in KorawitJung/thai-scam-alert. If it says to write nothing, stop.
> Otherwise pick the one scam type from the brief that is most useful to warn about today and that has
> no warning in `content/warnings/` from the last 7 days. Open the linked news articles and confirm the facts
> you use. Write two files, following the format of the existing files in those folders:
>
> - `content/warnings/<YYYY-MM-DD>-<type>.md`: `## th` and `## en` sections, each a `### ` title, one short
>   paragraph of facts from the articles, and 3-4 practical tips. Plain words, no fear-mongering, no Thai politics,
>   no names of private victims. Every number must come from a linked source listed in `sources:`.
> - `content/videos/<YYYY-MM-DD>-<type>.md`: a 30-second vertical video script (hook 0-3 s, 2-3 scenes,
>   a call to action with 1441, caption with hashtags, on-screen source line).
>
> Both files must have `status: draft`. Never write `status: approved`; only the owner approves.
> Run `pytest -q tests`, then commit only those two files to `main` with the message
> `draft: <id>` and push. Do not touch any other file.
