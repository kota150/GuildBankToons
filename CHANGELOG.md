# Changelog

All notable changes to GuildHold (formerly Un-Ninja Bank and Guild Bank Toons) are listed here.

## [1.1.0] - 2026-12-27

### Supplies and order review

Open **Supplies** with `/gbt supplies`. Ctrl-click a bank item, or enter its link or ID and quantity in Supplies, to set a personal target for your character in this guild. Enter 0 to remove a target.

Choose **Crafting**, **Hunts**, **Personal** or **Combined**. Combined adds the quantities for GuildForge's selected or linked list, all active unsent item hunts and the extra units you want to keep. It counts each bag stack once. GuildForge's selected personal withdrawals and active incoming orders also reduce the shortage. The forecast uses the last shared guild inventory. An open request can still be denied.

Click a row to skip it, or **Include all** to restore skipped materials. **Review order** shows exactly what each source would supply. The daily limit is checked before submission. Changed quantities or sources require another review. **Confirm requests** posts the selected quantities for approval. Mailing remains a separate action.

### Delivery inbox and stock checks

Use `/gbt inbox` for active deliveries addressed to this character, including requests another member placed for you. Use `/gbt short` to see orders with missing stock or no shared inventory snapshot. Hover over an order to inspect the shortage by item and the age of the snapshot. Search by item ID or name, including items beyond the first three shown in a bundle.

The forecast allocates approved requests first, then open requests from oldest to newest for each source. It includes gold and uses the latest shared figures. Search and filters leave this ordering intact. No stock moves when you inspect a forecast. If a request changes before you click, the add-on asks you to review it again.

### Request planning and personal duties

Open **Requests → To do** or type `/gbt work` for the oldest requests you can review or are responsible for mailing. Bank characters see their own mail duties. Officers handle requests from public guild bank tabs.

GuildForge orders can draw the same material from several bank characters and public tabs. The planner takes the largest available stock first, accounts for approved reservations and your own pending deliveries, then groups up to eight different items per request. Each request still follows guild approval and mail rules. If a daily limit blocks part of an order, the unplaced quantities are returned to the caller.

## [1.0.10] - 2026-11-29

### Fixed
- **Guild sync works again alongside the other guild addons.** The shared send budget in the last release could hold up short replies a guildmate was waiting for, so some syncs gave up and some guildmates didn't show as online.
- **Quick replies go first.** Short messages a guildmate is waiting for (GuildHold's offers and answers, GuildForge's roll calls and replies) skip ahead of long syncs and always have a few sends kept for them, so they arrive in time even while another addon is catching up.

## [1.0.9] - 2026-11-29

### Fixed
- **Fewer "The number of messages that can be sent is limited" warnings.** The game limits all addon messages a character sends, not each addon's, so this addon now shares one send budget with Village Command and GuildForge. When guildmates log in, all three reply in turn, instead of all at once, and the game no longer has to refuse any.
- **Discord companion:** setting `requests_webhook` (or pointing it at another channel) moves open and approved requests to that channel the next time the companion runs. A request already in that channel is edited in place, and the others are reposted there and removed from the old channel, without announcing an approval twice. Finished ones stay where they were.

## [1.0.8] - 2026-11-28

### Changed
- **Renamed to GuildHold** (formerly Un-Ninja Bank). Nothing to reinstall: the addon folder, your settings, `/gbt` and guild sync with older versions all stay the same.

### Added
- **Discord companion installer** for officers. On Windows, run *GuildHold Companion Setup.exe* from the GitHub release: no Python needed, Start menu entries for making an invite code and opening the log, and it's removed in Settings → Apps. On a Mac or Linux, download `GuildHold-Companion.zip` and double-click *Install on Mac.command* (or run `install-linux.sh`). Then paste an invite code. It finds WoW's saved file (or asks which account to read), runs the companion in the background and starts it at login. Running a newer installer updates it and keeps the settings; `--uninstall` removes it.
- **Several officers can run the companion at once** and they all edit the same Discord messages. `guildbanktoons_discord.py --invite` posts a sync message, which lists which Discord message is which, and prints an invite code for the installer. An older save on one PC doesn't overwrite a newer one, a request never moves back a step, and a message two PCs post at the same moment is kept once.
- Ready for a new name: the name lives in one place (`tools/rename.py` changes it everywhere it's shown), while the folder, SavedVariables, `/gbt` and the companion's install folder, service and `GBT1:` invite codes keep fixed names, so a rename won't make anyone reinstall. See `docs/RENAMING.md`.
- The companion's `--watch` waits for WoW's saved file if it isn't there yet, and keeps going when Discord or the network is down. `--log FILE` writes its output to a file.

## [1.0.7] - 2026-11-20

### Added
- **Category tabs on the Bank tab:** All, Materials, Patterns, Consumables, Gear, Crates, Containers and Other, each with a count. Items are sorted by the game's item type; crates, lockboxes and satchels go under Crates. They work with search, the Bags / Bank / Needs filter and every bank toon. On a narrow window the tabs drop their counts to fit.
- **Requests stay in step across the guild.** At login every guildmate compares a 7-day backlog (open and approved requests, and every request that changed in the last 7 days, whatever its status) with up to 3 guildmates, and swaps the whole backlog both ways when it differs. A bank toon that missed a request gets it, and a "mailed" it marked but logged out before sending reaches the guild at its next login (on it or an alt).
- **Officers' copies are trusted.** A request an officer or the guild master passes on is accepted at any status. It still only moves forward.
- Request changes are sent ahead of bank contents, and logging out with messages still waiting says so.
- The message log (`/gbt log`) shows each step of catching up on requests at login: what was asked for, who answered and how many arrived, so a request that doesn't reach a bank toon can be traced.

## [1.0.6] - 2026-11-18

### Fixed
- **Requests a bank toon missed now reach it.** At login the addon only asked for requests newer than the newest one it had, so a request it missed (logged out, on a loading screen or on an alt when it went out) never arrived once it had seen a newer one. Login now also compares open and approved requests with a guildmate and fills in any that are missing.

### Added
- **Officers can mark a request mailed.** Officers and the guild master see **Mailed** on approved requests in the Requests tab, for one a bank toon sent some other way (before its addon had the request, say). Guildmates need 1.0.6 to accept it.

## [1.0.5] - 2026-11-09

### Added
- **Requests for members without the addon.** Officers and the guild master get a **For** box in the request dialog: type the name of a guild member who asked somewhere else (in your Discord requests channel, say) and press **Put in**. The request is approved at once, the bank toon is told to mail it to that member, the member gets a whisper if they're online, and it shows on Discord like any other request.

## [1.0.4] - 2026-11-09

### Fixed
- The addon's name is spelled **Un-Ninja Bank** everywhere: the AddOns list, the window title, chat messages, Options, the minimap tooltip, donation mail and the Discord companion all said "Un-Nina Bank".

## [1.0.3] - 2026-11-08

### Fixed
- The Donate panel's list of attached items wraps inside the panel instead of running off its right edge.
- The Donate panel and its setting say "Ledger" instead of the old "Donations log".
- On WoW Forever, the Guild tab and `/gbt tag` no longer point you to guild info tags, which Forever's guild management doesn't support. Bank toons are set on the Guild tab.

## [1.0.2] - 2026-11-08

### Fixed
- **"Interface actions failed because of this AddOn"** no longer climbs in combat. WoW Forever blocks addons from reading the guild info text during combat; the addon now waits until combat ends to read it.

### Added
- If the game ever blocks something the addon does, it's noted in the message log and `/gbt debug`, and said once in chat, so it can be reported and fixed.

## [1.0.0] - 2026-11-07

First release, as **Un-Ninja Bank** (it started out as *Forever - Guild Bank Toons*; the addon folder is still `GuildBankToons`, so nothing else changes). Built for **WoW Forever**; also runs on Classic Era and Retail.

### The guild bank, shared
- **Bank toons:** the guild master or an officer adds the guild's bank characters on the Guild tab (up to 20). Their bags, bank and gold go to every guildmate running the addon, and guildmates pass them along, so the bank stays browsable while the bank toons are offline.
- **Forever's guild bank:** whoever opens it shares the tabs a chosen rank can see (the lowest rank by default, set by officers under Rules). Tabs only higher ranks can see never leave the game of whoever opened them.
- **Bank names:** officers can give any bank toon or guild bank tab a name the guild sees.
- **Item tooltips** show guild bank counts anywhere in the game.

### The window
- Game-style tabs along the bottom: **Bank**, **Requests**, **Ledger**, **Goals**, **Settings** and **Guild**. Resizable and scalable, and it remembers its place. Opens from the minimap button, the AddOns menu, Options → AddOns or `/gbt`.
- **Bank tab:** bank toons and guild bank tabs down the side, items laid out like a bag (icons, quality borders, counts), totals across toons with each toon's share on hover or in the List view, search, Bags / Bank / Needs filters, sorting, gold along the bottom.
- **Export** the inventory, ledger or gold history as CSV or text, ready to copy.
- The minimap button lines up with other addons' buttons (it joins LibDBIcon when another addon has loaded it) and follows square minimaps.

### Requests
- Click an item to request it: pick the bank toon, how many and a note. Officers, the guild master and bank toons approve or deny; approvers with the addon get an alert, officers without it get a whisper.
- Approved items are reserved until mailed. At the mailbox, the bank toon's **mail helper** fills in the mail and attaches exactly the right count, splitting a stack into a free bag slot first when it has to; sending it marks the request mailed.
- **Gold requests**, and requests for **several items** in one mail.
- **Craft orders:** the bank mails the materials to a crafter, who's told what to make and for whom.
- **Rules** set by officers: a daily item limit per member, and automatic approval of small requests for chosen ranks.

### Donations and the ledger
- A **Donate** panel beside the mail window fills in a donation to a bank toon; **Add needed items** attaches anything the guild needs from your bags.
- The bank toon confirms each donation when it opens its mailbox, and also logs mail from guildmates without the addon.
- The **Ledger** is the public record of what really moved: everything bank toons mail out and receive (donations, mail from outside the guild, moves between bank toons), and deposits and withdrawals of items and gold from Forever's guild bank log for shared tabs.

### Goals and needs
- **Gold goals** with a chart of the guild bank's gold over 30 or 90 days, goal lines, progress bars and the week's change.
- **Needs:** officers set target amounts for items; they show in the Bank tab's Needs view, in the Donate panel, and as low-stock alerts for officers.

### Discord companion (optional, not part of the addon download)
- A Python script that keeps one Discord message per bank toon up to date, posts requests (with optional role pings), thanks donors, keeps a goals message current (gold trend, goals, needs, top donors), and can write CSV files.

### Built for WoW Forever
- Reads Forever names as first name and surname in every form the game writes them, ignores realms, and tells your alts apart.
- Syncs politely: guildmates offer what they have and only one sends it, at the game's addon-message pace, holding messages while the game blocks addon chat.
- **`/gbt debug` and a message log** (Settings → Message log) show what's being sent, received and rejected, and why, ready to copy into a bug report.
- **For other addons:** `GuildBankToonsAPI` lets addons such as GuildForge show guild bank stock and request materials.
