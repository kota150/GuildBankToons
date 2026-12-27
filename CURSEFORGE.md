<!-- Paste everything below this line into the CurseForge project description (Markdown mode). -->

# GuildHold

**Your guild bank, open to the whole guild, even when the bank toons are offline.**

*Formerly Un-Ninja Bank: same addon, same settings, nothing to reinstall.*

GuildHold puts your guild's bank characters and guild bank in one window that every guildmate can browse. Ask for what you need in a click, donate by mail, and see exactly what came in and went out.

Built for **WoW Forever**. Also works on **Classic Era** and **Retail**.

![The Bank tab: bank toons down the side, items laid out like a bag](https://raw.githubusercontent.com/kota150/GuildBankToons/main/docs/screenshots/bank.png)

## Request planning and personal duties

### Supplies and order review

Open **Supplies** with `/gbt supplies`. Ctrl-click a bank item, or enter its link or ID and quantity in Supplies, to set a personal target for your character in this guild. Enter 0 to remove a target.

Choose **Crafting**, **Hunts**, **Personal** or **Combined**. Combined adds the quantities for GuildForge's selected or linked list, all active unsent item hunts and the extra units you want to keep. It counts each bag stack once. GuildForge's selected personal withdrawals and active incoming orders also reduce the shortage. The forecast uses the last shared guild inventory. An open request can still be denied.

Click a row to skip it, or **Include all** to restore skipped materials. **Review order** shows exactly what each source would supply. The daily limit is checked before submission. Changed quantities or sources require another review. **Confirm requests** posts the selected quantities for approval. Mailing remains a separate action.

### Delivery inbox and stock checks

Use `/gbt inbox` for active deliveries addressed to this character, including requests another member placed for you. Use `/gbt short` to see orders with missing stock or no shared inventory snapshot. Hover over an order to inspect the shortage by item and the age of the snapshot. Search by item ID or name, including items beyond the first three shown in a bundle.

The forecast allocates approved requests first, then open requests from oldest to newest for each source. It includes gold and uses the latest shared figures. Search and filters leave this ordering intact. No stock moves when you inspect a forecast. If a request changes before you click, the add-on asks you to review it again.

### Getting started

Open **Requests → To do** or type `/gbt work` for the oldest requests you can review or are responsible for mailing. Bank characters see their own mail duties. Officers handle requests from public guild bank tabs.

GuildForge orders can draw the same material from several bank characters and public tabs. The planner takes the largest available stock first, accounts for approved reservations and your own pending deliveries, then groups up to eight different items per request. Each request still follows guild approval and mail rules. If a daily limit blocks part of an order, the unplaced quantities are returned to the caller.

## See everything the guild has

- **One window, every bank.** Bank toons and the public guild bank tabs down the side, items laid out like a bag with icons, quality borders and counts.
- **Category tabs:** All, Materials, Patterns, Consumables, Gear, Crates, Containers and Other, each showing how many it holds.
- **Totals across toons.** 5 Linen Cloth on one toon and 40 on another shows as 45; hover to see who has what.
- **Always available.** The bank toons share their bags, bank and gold, and guildmates pass it along, so you can browse while they're offline.
- **Forever's guild bank too.** Tabs the guild chooses to share show up alongside the bank toons. Tabs only higher ranks can see are never shared.
- **Tooltips everywhere:** hover any item to see how many the guild bank has.

## Ask for it in a click

- Click an item, pick the bank toon and how many, add a note. Officers get an alert (or a whisper if they don't have the addon) and approve or deny.
- Approved items are **reserved** so nobody else is promised the same stack.
- The bank toon's **mail helper** fills in the mail and attaches exactly the right count. Sending it closes the request.
- Ask for **gold**, or **several items in one mail**.
- **For guildmates without the addon:** officers can put in a request for anyone in the guild (say, someone who asked in Discord). It's approved at once and mailed to them.

![Asking for an item: pick the bank toon, how many, and a note](https://raw.githubusercontent.com/kota150/GuildBankToons/main/docs/screenshots/request-dialog.png)

![Requests waiting for an officer to approve or deny](https://raw.githubusercontent.com/kota150/GuildBankToons/main/docs/screenshots/requests.png)
- **Craft orders:** the bank mails the materials straight to a crafter. Works with [GuildForge](https://www.curseforge.com/wow/addons/guild-forge-guild-profession-tracker), which adds "Get mats from guild bank" to its recipes.

## Donate by mail

- A **Donate** panel beside the mail window addresses your donation and attaches what the guild needs most with one button.
- The bank toon confirms each donation when it opens its mail, and the donor gets a thank-you.

## A ledger of what really moved

The **Ledger** shows everything that came in and went out: what bank toons mail and receive, and the deposits and withdrawals (items and gold) from the guild bank's own log, for the tabs the guild shares.

![The Ledger: what came in and went out](https://raw.githubusercontent.com/kota150/GuildBankToons/main/docs/screenshots/ledger.png)

## Goals, needs and rules

- **Gold goals** with a chart of the bank's gold over 30 or 90 days.
- **Needs:** officers set how much of an item the guild wants; members see what's short, and officers get a heads-up when stock runs low.
- **Rules:** a daily request limit, automatic approval of small requests for chosen ranks, and whether members can ask for gold.

![Goals: the guild bank's gold over time, a gold goal and what the guild needs](https://raw.githubusercontent.com/kota150/GuildBankToons/main/docs/screenshots/goals.png)

## Discord (optional)

A small companion script ([setup on GitHub](https://github.com/kota150/GuildBankToons#discord)) keeps a Discord message per bank toon up to date, posts requests with optional role pings, thanks donors, and keeps a goals message current. One guildmate runs it on their PC; it's not part of the addon download.

## Also in the box

- **Export** the inventory, ledger or gold history as CSV or text, ready to paste into a spreadsheet.
- **Settings for everything** in the window, no slash commands needed; the window resizes and scales to fit any screen.
- **Minimap button** that lines up with your other addons' buttons.
- **WoW Forever ready:** first names and surnames, alts kept apart, and messages held while the game blocks addon chat.

## Getting started

1. Install GuildHold and log in.
2. **Guild master or an officer:** open the window (minimap button or `/gbt`), go to the **Guild** tab and add your bank toons.
3. Log in on each bank toon once and visit the banker, so its bank is read.
4. Get your guildmates to install it: everyone running it helps keep the bank up to date for everyone else.

| Command | What it does |
| --- | --- |
| `/gbt` | Open or close the window |
| `/gbt settings`, `/gbt goals`, `/gbt ledger`, `/gbt gm` | Open a tab |
| `/gbt sync` | Ask the guild for the latest contents |
| `/gbt status` | Show your name, guild, bank toons and sync counters |

Found a bug or have an idea? [Open an issue on GitHub](https://github.com/kota150/GuildBankToons/issues).
