# Netherworld Chronicle: The Witch's Fate

[中文](README.md) · [Introduction and features](INTRO.en.md) · [Original and port](COMPARE.en.md)

This is an unofficial port. It has no connection with the original developer or publisher. The rights to the original belong to their owners.

The game has Chinese and English. The port made the English text, and no native speaker checked it. "Netherworld Chronicle" is the title that the game shows. "The Witch's Fate" is our translation of the subtitle.

Version: 0.1.20

Port status: preview, porting in progress.

## Where to play

This site offers only the browser version. Packages for each platform come when the port is complete.

- Computer: use a keyboard or a gamepad.
- Phone and tablet: use the buttons on the screen. You do not need a keyboard. We tested this only in a phone simulation on a computer.
- The browser keeps your saves. If you clear the browser data, you lose them.
- On the first start, the game uses the language of the browser. To change it, use "Language" on the settings page.

## Controls

| Action | Keyboard | Gamepad | Touch |
|---|---|---|---|
| Move, move the cursor | Arrow keys, or W A S D | D-pad, or left stick | Direction pad |
| Attack, confirm | Space, Z, J | A | Large button |
| Open the game menu, confirm | Enter, keypad Enter | Start | Menu button |
| Go back. On a map, open the paid menu (free in this version) | Esc, X, Backspace | B | Back button |
| Skills 1, 3, 7, 9 | Number keys 1, 3, 7, 9 (also on the keypad) | X, Y, left shoulder, right shoulder | Four skill buttons |
| Quick item * | Q, * | Push the left stick | * button |
| Quick item # | E, # | Push the right stick | # button |
| Speed (1× to 4×) | Tab | No default | Speed button |
| Settings page of the port | F10 | Left trigger | Gear |
| Quick save, save page, quick load | F5, F6, F9 | "Saves" on the settings page | Gear, then "Saves" |
| Full screen | F11 | "Fullscreen" on the settings page | "Fullscreen" on the settings page |

Mouse: the wheel moves the menu cursor. The right button goes back.
You can change the keyboard keys and gamepad buttons in "Key bindings..." on the settings page. On a phone, this item shows only after you use a physical keyboard or gamepad.
"Controls" on the settings page lists the current keys.
"Touch controls" is "Auto" by default. A computer with no touch screen does not show the touch buttons. To show them, set it to "On".
The gamepad controls were not tested with a real gamepad.

## Picture

"Display" on the settings page has three choices:

- "Classic": the 240×320 picture of the original.
- "Widescreen": a wider window shows more of the map.
- "HD": the same view as widescreen, with 4× art and an outline font.

In story scenes, widescreen and HD also show only the original picture size, with black around it.

## Accessibility

These two settings are off by default. Turn them on on the settings page.

- Auto-attack: tap the attack button once to attack without a stop. When the hero stands still, tap again to stop.
- Slow mode: the game runs at half speed.

## Saves

- "Continue" in the title menu loads the original save.
- Before the first use of "Quick Save" on the "System" tab, you must confirm it. It is free.
- The port also has 3 manual save slots and 1 autosave slot. F6 opens the save page. Each slot shows a small picture, the map name, the level, and the play time.
- F5 saves to the current slot. F9 loads the current slot.
- After a load, the hero is at the place where you entered the current map.
- The port autosaves when you enter a new map, at intervals, and when the window loses focus. You can turn off "Autosave" on the settings page.
- On the load page, you can export, import, and delete saves. Press confirm a second time to write over a save on the save page, to import into a used slot, or to delete a save.

## Known problems

- Phone browser: it is possible that the system keyboard does not show when you name the hero. You can keep the default name. This was not tried on a real phone.
- Safari, iPhone, iPad, and real phones were not tested.
- In chapter 31 you must carry three collection items, and the bag can be too small. Open "System" in the game menu, then "Game Cheats", then "Bigger Item Bag" (free in this version). The game shows a hint when the space is low.
- One late exit leads to a map that you cannot leave. The original does this too. The port writes no autosave on that map. Load an earlier autosave or a manual slot.
- In some story scenes, the picture stops if a monster blocks the way. The original does this too. Set "Let stuck cutscenes continue" to on in the settings page.

## Changelog

### 0.1.20 (2026-12-26)
- New English version. On the first start the game uses the system language. You can change it on the settings page.
- New title menu item "More Games". It opens the web page of this porting project.
- New auto-attack and slow mode, both off by default.
- New frame rate limit option.
- In the web version, "Exit" now loads the page again.
- In phone and tablet browsers, the buttons of the settings page are larger.
- Fixed: in the web version, touch buttons went off the screen after you turned the phone or changed the window size.
- Fixed: in the web version on iPad, you could not open the settings page after you turned the touch controls off.
- Fixed: a notch or the gesture bar covered pages of the port.
- The port writes no autosave on the map that you cannot leave.
- The game shows a hint when the bag is almost too small for the collection items.
- This site offers the browser version from this version.
- Saves are compatible: not confirmed

### 0.1.19 (2026-12-25)
- Fixed: in the Android version, a volume, mute, headset play, or back key made the key settings button show on the settings page.
- Saves are compatible: not confirmed

### 0.1.18 (2026-12-25)
- New widescreen and HD picture.
- New: smooth motion, high contrast, delete save, a controls guide, and a license page.
- New option "Let stuck cutscenes continue", off by default.
- Separate volume for music and sound effects. A SoundFont option for the music.
- With only a gamepad, the left trigger opens the settings page, and you can push the buttons on the pages.
- Fixed: in the web version, a save was lost if you reloaded the page too soon.
- Fixed: a quick save right after a load could write over the save that you loaded.
- Fixed: in the web version at phone sizes, the touch buttons were in the wrong place.
- Fixed: the colors of some grey maps.
- The small save pictures no longer include the gear and messages.
- The packages now contain the full third-party license texts.
- Saves are compatible: not confirmed

### 0.1.17 (2026-12-23)
- The game shows all dialog and text, with no empty boxes for missing characters.
- Saves are compatible: not confirmed

### 0.1.16 (2026-12-23)
- The game speed agrees with the original.
- Paid features of the original are free.
- The event scripts were compared with the original.

### 0.1.14 to 0.1.15 (2026-12-23)
- New save page: 3 save slots, 1 autosave slot, and a small picture for each slot.
- You can export and import save files.
- The game keeps a backup of each save and checks it.
- The advertisements and the SMS billing of the original are removed.
- The web version pauses and autosaves when its window loses focus.

### 0.1.12 to 0.1.13 (2026-12-22)
- New touch keys, settings page, key binding page, and layout page for the touch keys.
- New game speed from 1x to 4x.
- The web version plays music again.

### 0.1.3 to 0.1.9 (2026-12-14 to 2026-12-15)
- The music loop has no gap. The hit sound is quieter.
- Some map tiles no longer show over a black screen in a scene.

### 0.1.0 to 0.1.2 (2026-12-14)
- First packages. New application icon. The web version starts in a browser.

## Third-party licenses

Godot (MIT) and the third-party parts of the engine, the Fusion Pixel 12px and LXGW WenKai fonts (SIL OFL 1.1), the GeneralUser GS SoundFont, and runtime libraries (Apache 2.0, MIT). The code written for the port is under the MIT license. The original content is not. The full texts are in the game. See "About and licenses" on the settings page.
