# Heroes of Time and Space: The Time-Traveling Swordswoman

[中文](README.md) · [Introduction and features](INTRO.en.md) · [Original and port](COMPARE.en.md)

This is an unofficial port. It has no connection with the original developer or publisher. The rights to the original belong to their owners.

The English title and names are translations. The original title is 时空英雄之穿越侠女传.

Version: 0.14.1

Port status: preview, porting in progress.

## How to play

Until the port is complete, this site has only the browser version of this game. On the game page, select Play in the browser.
On a computer, use the keyboard. On a phone or tablet, use the touch keys of the play page. We did not try them on a real device.

## Controls

| Action | Keyboard | Gamepad | Touch |
|---|---|---|---|
| Move, select in menus | Arrow keys, WASD, 2/4/6/8 | D-pad, left stick | Not supported |
| Attack, confirm, next dialog page | Enter, Space, Z, 5 | A, Start | Not supported |
| Back, skip the opening | Esc, X, Backspace | B | Not supported |
| Fast dash | Press 4 or 6 two times | Not confirmed | Not supported |
| Clone assist (when the assist bar is full) | 1 | Not supported | Not supported |
| Power attack (uses the rage bar) | 3 | Not supported | Not supported |
| Recover | 7 | Not supported | Not supported |
| Ultimate attack | 9 | Not supported | Not supported |
| Answer for a finishing move (when a general is dazed) | 1–9 | Select a number with the directions, then A | Not supported |
| Quick save | F5 | Not supported | Not supported |
| Save page | F6 | Not supported | Not supported |
| Quick load | F9 | Not supported | Not supported |

At start, the game asks you a question about sound. This version has no sound.

## Known problems

- There is no sound.
- You can play the prologue (前言, a tutorial), chapter 1, chapter 2, and two stages of chapter 3 (进攻洛阳 and 洛阳大捷). Other routes show 尚未移植 ("not ported yet").
- Some menu items show 尚未移植. In the main menu, these are Help and Settings. In the menu before a level, they are hero selection (选择武将) and hero attributes (人物属性).
- In a level, Esc does not open a menu.
- A gamepad has no number keys, so it cannot do the number-key attacks.
- The game has no touch buttons, and a tap on the game does nothing. On a phone or tablet, use the touch keys of the play page.
- We tried the browser version only in Chrome.

## Changelog

### 0.14.1 (2026-12-26)
This entry also includes the changes of 0.14.0. Levels 1 to 3 in older entries are now chapters 2 and 3.
- A new game starts as in the original: first the prologue (前言, a tutorial), then chapter 1.
- The screen flashes black and red during the ultimate attack.
- A gamepad can answer finishing moves.
- In the browser version, Quit (退出) goes back to the start.
- A problem that could overwrite saves is corrected.
- Many details now match the original.
- This site now has the browser version.
- Saves are compatible: not confirmed

### 0.13.34 (2026-12-26)
- The clone assist on number key 1 now works: the screen gets dark, and a clone comes and attacks.
- The attack power of the hero is the original value again. It is higher than in the last version.
- The timing of dialogs, portals, the camera, and idle hints is closer to the original.
- A Linux ARM64 package is added.
- Saves are compatible: not confirmed

### 0.13.33 (2026-12-25)
This entry also includes the changes of 0.13.32.
- You can now complete level 3. The generals attack, and the exit works.
- The generals, flying objects, portals, and rain of level 3 now match the original.
- The hero movement was made again from the original. Portals, arenas, enemy walking, and ultimate attacks are closer to the original.
- The About item (关于) in the main menu now opens. It has the full license texts.
- Saves are compatible: not confirmed

### 0.13.31 (2026-12-25)
- You can now go to level 3.
- This version adds the opening scene, the title screen, and the main menu.
- The battle screen now shows enemy health bars, the combo count, the forward arrow, and scrolling hints.
- The battle screen also shows the level-up effect and the mark on a dazed enemy general.
- Saves are compatible: not confirmed

### 0.13.30 (2026-12-25)
- You can play level 1 from the start to the victory page with keys only.
- New portals, switches, arena, dash, combos, and finishing moves against generals.

### 0.13.27 to 0.13.29 (2026-12-24)
- After level 1, the game continues to level 2 with its story scenes.
- Scene dialog shows, turns pages, and closes.
- Two third-party advertisement pages at the start are removed.
- Enter, Space, Z, and the gamepad A and Start buttons attack and confirm dialog.

### 0.10.0 to 0.13.26 (2026-12-20 to 2026-12-24)
- New quick save, quick load, autosave, and save pictures.
- You can complete level 2 along its route.
- New status display on the battle screen.

### 0.1.0 to 0.9.0 (2026-12-19 to 2026-12-20)
- First packages. Start screens, map view, movement, enemies, and close combat came step by step.

## Third-party licenses

Godot (MIT), Fusion Pixel 12px pixel font (SIL OFL 1.1). You can read the full texts on the About page (关于) in the game.
