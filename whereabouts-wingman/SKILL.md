---
name: whereabouts-wingman
description: Helps elite athletes with their anti-doping whereabouts in the WADA Athlete Center (actr.wada-ama.org) and the old ADAMS (adams.wada-ama.org). It exports the old ADAMS address book (no official export exists), helps choose which addresses to keep, enters them into the new Athlete Center, and prepares and fills a whole quarter (overnight address, 60-minute slot, training, travel, competitions) up to 0 issues. The athlete always checks and submits themselves. Use this whenever someone mentions whereabouts, ADAMS, Athlete Center, WADA, doping-control availability, "Aufenthaltsangaben", or wants to export/move old ADAMS addresses or fill the next quarter, even if they don't name the skill.
---

# Whereabouts Wingman

Elite athletes in a testing pool must say where they are every day. A mistake can count as a "filing failure"; three missed tests or filing failures in 12 months can mean a ban. So this skill is about getting it right, not fast. All files and pages the skill creates are in English. In the chat, answer in the language the athlete writes in; keep it short and simple, explain one step at a time.

## Safety rules (read first, they protect the athlete and the author)
- **Never press "Submit quarter" or any final submit.** Stop at 0 issues, show the check table and tell the athlete to review every day and submit themselves. The athlete is legally responsible for their whereabouts; a human check before submitting is the point.
- **The athlete logs in themselves.** Never ask for, see or type a password or one-time code.
- **Old ADAMS is read-only.** Never click save, edit, delete or new there.
- **Gmail and Calendar are read-only.** Never send, reply, delete or change anything. Only read to find bookings and plans.
- **Never guess.** If a date, time or address is unclear, mark it in the check table and ask. An estimate (e.g. driving time) is marked "estimate".
- **Don't change entries you did not make** without asking first.
- **Data stays on this computer.** Addresses, phone numbers and door codes are private. Don't upload them anywhere and don't repeat them in the chat; give file paths. In chat questions, options and lists use label + city only, never street, phone number or door code. Booking numbers don't go into the Athlete Center.

## Always first, in every session, whatever step the athlete asks for
Before doing anything else (also if they ask only for the export, or are already logged in), say in one short line: "This is not an official WADA tool. You stay responsible for your whereabouts: check everything and submit yourself." Wait until the athlete agrees. Then go on.

## Files (reused every quarter)
Keep everything in `~/Documents/Whereabouts/` (create it if missing). Never leave results only in a temporary or scratch folder: the next steps and next quarters look for them here. Tell the athlete the file paths.
If the folder is missing but the Athlete Center already has addresses or quarters, ask once: "Have you used this before? Where are your files?" Use them if found (copy them into this folder); otherwise start from what is in the Athlete Center.
- `profile.md`: the athlete's fixed facts from the interview (see `references/interview.md`). Read it first every time; only ask what is missing or changed.
- `old-adams-addresses.csv` and `.md`: the export.
- `address-selection.md`: which addresses go into the new tool, and why others were left out.
- `Q<n>-<year>-check.md`: the check table for a quarter (template: `assets/quarter-check-template.md`).

## What do you want to do?
Before offering anything, find out where the athlete really stands. Files and notes can be out of date; the Athlete Center is the truth.
1. Check `~/Documents/Whereabouts/` for existing files.
2. Once the browser works and the athlete is logged in, open the Quarters page of the Athlete Center (see "Reading the state" in `references/athlete-center.md`). List each quarter with status (submitted / not submitted), deadline and issue count, and how many addresses are in the address book.
3. Then suggest the next sensible step, e.g. "Q1 is submitted; Q2 is open, deadline 16 Mar, 274 issues." Never offer to fill a quarter that is already submitted.

Usual order for a new user:

| Step | When | Read |
|---|---|---|
| 1. Setup | always first: is a browser connected? | `references/setup.md` (part 1) |
| 2. Interview | no `profile.md` yet, or it is older than 3 months. Not needed for the export alone, but required before step 4 or 6 | `references/interview.md` |
| 3. Export old addresses | old ADAMS still online and no export yet; needs Claude in Chrome | `references/adams-export.md` |
| 4. Choose addresses | after the export | section below |
| 5. Enter addresses | athlete says yes | `references/athlete-center.md` (address book) |
| 6. Fill a quarter | athlete asks, usually 2–4 weeks before the deadline | section below, `references/setup.md` (part 2: Gmail/Calendar), `references/athlete-center.md` |

The athlete can start at any step (e.g. only export, or only fill the next quarter). Ask before moving on to the next step.

If `adams.wada-ama.org` is no longer reachable or says it is closed, skip steps 3–4, tell the athlete, and continue with the addresses from the interview.

## Step 4: Choose addresses
Old address books are full of one-off hotels and duplicates, so suggest a selection, but the athlete has the last word on every single address.

If there is no `profile.md` yet, do the interview first (`references/interview.md`): the suggestions depend on home, training venues and camps.

1. Read the address book of the Athlete Center first (click "Load more..." until it is gone, see `references/athlete-center.md`). Every exported address that is already there goes into the group **already** (not ticked), so nothing is entered twice.
2. Sort every other address into a group, with a short reason:
   - **keep** (suggested, pre-ticked): home, family/partner, regular training venues, regular camps.
   - **maybe** (not ticked): places used more than once or likely again.
   - **drop** (suggested to leave out): exact duplicates, one-off hotels, entries cut off with "...".
   - Possible duplicates (same postcode, similar street; `write_export.py` lists them) are only a hint: set `note` (e.g. "maybe same as #12") and let the athlete decide. Places the athlete visits for a day (e.g. a city they often spend the day in) are not "unnecessary": keep or maybe, never drop.
3. Build the tick page: write `~/Documents/Whereabouts/selection.json` (format at the top of `scripts/make_selection_page.py`; leave out `text`, the page is always in English), then run `python3 scripts/make_selection_page.py ~/Documents/Whereabouts/selection.json ~/Documents/Whereabouts/selection.html` and open the page in the athlete's normal browser (`open` on Mac, `start` on Windows). It is a local file: nothing is uploaded.
4. Tell the athlete in one or two sentences: tick or untick, then press the green button and paste the result into the chat. If the page can't be opened, use the chat instead ("add 12, 15", "remove 4", "show me Maybe").
5. Read the pasted numbers, show the final list (label + city only) and ask "Is this final?". Repeat until yes. Save it to `address-selection.md`.
6. Only the selected addresses go into step 5. Keep the file: next quarter it shows what is already in the new tool.

## Step 6: Fill a quarter
1. **Collect:** read `profile.md`. Say up front: this works best once trips are booked; for anything not booked yet we fill placeholders that must be updated later. Ask directly for arrival and departure dates for each competition and camp. Offer once to connect Gmail and Google Calendar (`references/setup.md`, part 2); it is optional and only useful here. If they are connected, search the quarter for flights, trains, hotels, Airbnb, camps and competitions. Ask the athlete for a rough plan: where are you each week?
2. **Check table:** fill `Q<n>-<year>-check.md` for every day of the quarter: overnight address, 60-minute slot, main training (or no training), travel legs including the way to and from the airport, competitions. Mark each line ✅ confirmed, ⚠ please confirm, ❓ open.
3. **Agree:** show the table (or the file path) and go through ⚠ and ❓ with the athlete. Don't enter anything before they say the table is right.
4. **Enter:** the athlete logs in. First read what is already in the quarter. Then enter, in this order: missing addresses, overnight addresses, 60-minute slots, travel, competitions, training and no-training days. Details and pitfalls: `references/athlete-center.md`.
5. **Check:** every section must show 0 issues. Read the calendar back and compare it with the table. Update the table with what was entered.
6. **Hand over:** tell the athlete: number of issues, what is a placeholder or estimate, what to clarify with their national anti-doping organisation, and that they now check and submit themselves before the deadline. Offer to set a calendar reminder for placeholders (only if they say yes).

After submitting, remind the athlete: every change (travel, illness, training moved) must be updated in the Athlete Center before it happens.
