# Whereabouts Wingman

A free Claude skill for athletes in an anti-doping testing pool. It helps with the whereabouts in the **WADA Athlete Center**.

> ## ⚠️ Read this before you download it
> - **This is not an official tool.** It is not made, checked or endorsed by WADA, ADAMS, any national anti-doping organisation or any sports federation.
> - **You stay fully responsible for your whereabouts.** Claude can make mistakes. Check every day of every quarter yourself before you submit. **Claude never submits for you.**
> - **No warranty, no liability.** You use it at your own risk. The authors are not liable for missed tests, filing failures, sanctions or any other damage, as far as the law allows (see [LICENSE](LICENSE)).
> - **Your data stays on your computer.** The skill saves files only in `~/Documents/Whereabouts/`. It does not upload them. Claude itself still processes what it reads; see Anthropic's privacy terms.
> - If you are unsure about a rule, ask your national anti-doping organisation.

## What it does
1. **Setup:** checks that Claude can use your browser and explains how to connect it if it can't.
2. **Short interview:** home address, training venues, usual times, saved as a profile for the next quarters.
3. **Export your old ADAMS addresses** into a list (CSV + table). ADAMS has no official export. Read-only: nothing is changed in ADAMS. Works only while the old ADAMS is online.
4. **Choose your addresses** on a simple tick page. Claude suggests a selection, you decide.
5. **Enter them into the new Athlete Center** (optional).
6. **Prepare a quarter** (optional): a day-by-day check table, then Claude fills it in up to 0 issues. Gmail and Google Calendar can be connected here (read-only) so you type less. **You check and submit yourself.**

## What you need
- A paid Claude plan (Pro, Max, Team or Enterprise).
- Claude Code (terminal or the Claude desktop app) and the "Claude in Chrome" extension (needed for the ADAMS export; the desktop app's built-in browser cannot run the export).
- Your own login for the Athlete Center. You always log in yourself; Claude never sees your password.

## Install
**Easiest:** open Claude Code and paste:

```text
Please check this skill for safety, then install it into ~/.claude/skills/: https://github.com/rohricoffee-web/whereabouts-wingman
```

Then start a new session and say: "Help me with my whereabouts."

**By hand:** download this repository (green "Code" button → "Download ZIP"), unzip it, and copy the folder `whereabouts-wingman` into `~/.claude/skills/`. Mac/Linux, from the unzipped folder:

```bash
mkdir -p ~/.claude/skills && cp -R whereabouts-wingman ~/.claude/skills/
```

Then start Claude Code and say: "Help me with my whereabouts."

Before you install any skill, you can ask Claude to read it and check it for safety. This one is plain text plus one small Python script (`scripts/make_selection_page.py`) that builds the tick page.

## License
MIT, see [LICENSE](LICENSE). Free to use and share.
