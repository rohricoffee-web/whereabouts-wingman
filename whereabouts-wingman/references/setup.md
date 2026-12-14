# Setup

Part 1 (browser) is needed for every step. Part 2 (Gmail/Calendar) is only offered in step 6, before filling a quarter.

## 1. Browser (needed for everything in ADAMS and the Athlete Center)
Check which browser tools you have:
- `mcp__claude-in-chrome__*` → Claude in Chrome (the athlete's own Chrome). Best choice: they are often already logged in.
- `mcp__Claude_Browser__*` → the built-in browser of the Claude desktop app. Works too; the athlete logs in inside that pane.

Test it: open https://actr.wada-ama.org and read the page. If it works, go on.

If no browser tool exists or it can't connect, explain step by step and wait:
1. A paid Claude plan is needed (Pro, Max, Team or Enterprise).
2. Install the "Claude in Chrome" extension from the Chrome Web Store and sign in with the same Claude account.
3. In Claude Code in the terminal: start with `claude --chrome`, or type `/chrome` and choose connect / reconnect.
4. In the Claude desktop app (Code tab): the built-in browser can be used instead; no extension needed.
5. Then try again. Common causes if it still fails: extension signed in to another account, Chrome closed, or the extension is asleep (`/chrome` → reconnect).

Never ask the athlete to type their password into the chat. They log in themselves in the browser.

## 2. Optional, only before filling a quarter: Gmail and Google Calendar
Not needed for the address export or import. Connected, Claude can find bookings and plans by itself, so the athlete has to type much less. Ask if they want this; it is optional.
- In the Claude app: Settings → Connectors → connect Gmail and Google Calendar (names can differ slightly; search "Connectors" in the Claude help if needed).
- Tell the athlete: Claude only reads, it sends and changes nothing. They can disconnect any time.
- Check it works by listing next week's calendar events (don't show private details beyond what is needed).
