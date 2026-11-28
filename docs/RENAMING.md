# Renaming the addon

The name is display-only. Run:

```bash
python3 tools/rename.py "New Name"
```

That shows every change; add `--apply` to make them. It updates the TOC titles, `GV.NAME` in `GuildBankToons.lua`, `APP_NAME` in the companion and installer, the Windows setup and zip file names, and the README, CurseForge page and companion README. Then it lists what's left by hand (CHANGELOG line, "formerly" note, CurseForge project name and logo).

## What never changes, and why

| Stays | Because |
| --- | --- |
| The `GuildBankToons` folder and `.toc` file names | The CurseForge app and every install know the addon by its folder. A new folder is a new addon: players would have to reinstall, and they'd lose their settings. |
| `GuildBankToonsDB` (SavedVariables) | That's where every player's copy of the bank, requests, ledger and settings is saved. |
| The `GBTOONS` addon message prefix | Old and new versions keep talking to each other during the switch. |
| `/gbt` | Players and officers have it memorized; macros use it. |
| The broker name `Guild Bank Toons` | Minimap button positions are saved under it. |
| The companion's install folder (`GuildBankToons`), service (`guildbanktoons-companion`), LaunchAgent (`com.guildbanktoons.companion`), registry key, `GuildBankToonsCompanion.exe` | A newer installer finds, stops and updates the older install by these. |
| The sync file (`guildbanktoons-sync.json`) and `GBT1:` invite codes | PCs that are already set up keep sharing the same Discord messages, and old invite codes keep working. |

## CurseForge

Renaming the project in its settings keeps the project ID (1789595), the downloads and the followers, and updates go out as usual. The URL slug is separate: changing it breaks old links, so leave it unless the old name has to go completely.
