# Netherworld Chronicle: The Witch's Tale

[中文](README.md) · [Introduction and features](INTRO.en.md) · [Original and port](COMPARE.en.md)

This is an unofficial port. It has no connection with the original developer or publisher. The rights to the original belong to their owners.

The game has Simplified Chinese, Traditional Chinese, English, Japanese, French, Russian, and Spanish. The port made all the text except Simplified Chinese, and no native speaker checked it. "Netherworld Chronicle: The Witch's Tale" is the title that the English version of the game shows.

Version: 0.1.24

Port status: port complete (2026-12-27). The last play test is not done.

## Where to play

Play in the browser, or download the version for Windows, macOS, Linux, or Android.

- Computer: use a keyboard, a gamepad, or only the mouse.
- Phone and tablet: use the buttons on the screen. You do not need a keyboard. We tested this only in a phone simulation on a computer.
- The browser keeps your saves. If you clear the browser data, you lose them.
- On the first start, the game uses the language of the browser. To change it, use "Language" on the settings page.

## Download and install

Download a package at the top of the game page or from the GitHub release page. The release page also has `SHA256SUMS.txt` to check your download.

### Browser

- Play in the browser without an installation. The browser must support WebGL2.
- `mojie-0.1.24-web.zip` holds the web files. Put them on a static web server.
- We checked it only in Chrome on a computer. It was not checked on a real phone, Safari, or Firefox.

### Windows

1. Download `mojie-0.1.24-windows.zip` and unpack it.
2. Run `project-2.exe`.
3. The program is not signed. If SmartScreen shows, click "More info", then "Run anyway".

We did not run it on a Windows computer before this release.

### macOS

1. Download `mojie-0.1.24-macos.zip` and unpack it.
2. Open the app.
3. The app is not signed or notarized. If macOS blocks it, open "System Settings", then "Privacy & Security", and click "Open Anyway".

It supports Intel (macOS 10.13 or later) and Apple silicon (macOS 11 or later). It started on one Mac when it was built. The first launch after a download was not tested.

### Linux

Select the package for your processor.

1. For x64 (Intel, AMD), download `mojie-0.1.24-linux.zip`. For ARM64, download `mojie-0.1.24-linux_arm64.zip`.
2. Unpack it.
3. Run `./project-2.x86_64`. For ARM64, run `./project-2.arm64`.
4. The program is not signed. If it does not start, add the execute permission with `chmod +x`.

We did not play it on a Linux desktop before this release.

### Android

1. Download `mojie-0.1.24-android.apk`.
2. When the system asks, allow apps from unknown sources.
3. Install it.

You need Android 7.0 or later. A debug key signs the package. If the key changes later, you must remove the old version first. This also removes the saves, so export them first.

This version was not tested on a real device. There is no iOS package.

## Controls

| Action | Keyboard | Gamepad | Touch |
|---|---|---|---|
| Move, move the cursor | Arrow keys, or W A S D | D-pad, or left stick | Direction pad |
| Attack, confirm | Space, Z, J | A | Large button |
| Open the game menu, confirm | Enter, keypad Enter | Start | Menu button |
| Go back. On a map, open the paid menu (free in this version) | Esc, X, Backspace | B | Back button |
| Skills 1, 3, 7, 9 | Number keys 1, 3, 7, 9 (also on the keypad) | X, Y, left shoulder, right shoulder | Four skill buttons |
| Quick item 1 | Q, * | Push the left stick | * button |
| Quick item 2 | E, # | Push the right stick | # button |
| Speed (1× to 4×) | Tab | No default | Speed button |
| Settings page of the port | F10 | Left trigger | "Settings" in the title menu or on the "System" tab |
| Quick save, save page, quick load | F5, F6, F9 | "Saves" on the settings page | "Settings", then "Saves" |
| Full screen | F11 | "Fullscreen" under "Display" | "Fullscreen" under "Display" |

Mouse (you can play with the mouse only):
- Hold the left button to walk toward the pointer. Click twice to run.
- Right-click, or click your hero, to attack and to talk.
- Click a skill or item slot to use it. Click the icon at the bottom left to open the menu.
- In menus and dialogue, left-click to choose, use the wheel to move, and right-click to go back. Slots and "System" options need two clicks.
You can change the keyboard keys and gamepad buttons in "Key bindings..." on the settings page. On a phone, this item shows only after you use a physical keyboard or gamepad.
"How to play" on the settings page lists the current keys.
"Touch controls" is "Auto" by default. A computer with no touch screen does not show the touch buttons. To show them, set it to "On".
The gamepad controls were not tested with a real gamepad.

## Picture

"Display mode", under "Display" on the settings page, has three choices:

- "Classic": the 240×320 picture of the original.
- "Widescreen": a wider window shows more of the map.
- "HD": the same view as widescreen, with 4× art and an outline font.

In story scenes, widescreen and HD also show only the original picture size, with black around it.

## Accessibility

These two settings are off by default. Turn them on on the settings page.

- Auto-attack: tap the attack button once to attack without a stop. When the hero stands still, tap again to stop.
- Slow mode: the game runs at half speed.

## Content packs and challenges

- "Content packs" on the settings page has 4 switches, all off by default: extra gear and items, extra skills, elite monsters, and hard mode.
- A switch takes effect from the next new game. A loaded save uses the packs that it recorded.
- "Challenges and records" on the settings page has boss rematches, challenges, the bestiary, achievements, and the story recap.
- Hard mode has no revival on the spot. Save often.

## Saves

- "Continue" in the title menu loads the original save.
- Before the first use of "Quick Save" on the "System" tab, you must confirm it. It is free.
- The port also has 3 manual save slots and 1 autosave slot. F6 opens the save page. Each slot shows a small picture, the map name, the level, and the play time.
- F5 saves to the current slot. F9 loads the current slot.
- After a load, the hero is at the place where you entered the current map.
- The port autosaves when you enter a new map, at intervals, and when the window loses focus. You can turn off "Autosave" on the settings page.
- On the load page, you can export, import, and delete saves. Press confirm a second time to write over a save on the save page, to import into a used slot, or to delete a save.

## Known problems

- The last full play test is not done.
- The sound question at the start shows in Chinese. We saw this in a Japanese browser.
- Phone browser: it is possible that the system keyboard does not show when you name the hero. You can keep the default name. This was not tried on a real phone.
- Safari, iPhone, iPad, and real phones were not tested.
- In chapter 31 you must carry three collection items, and the bag can be too small. Open "System" in the game menu, then "Game Cheats", then "Bigger Item Bag" (free in this version). The game shows a hint when the space is low.
- One exit late in the game leads to a map that you cannot leave. The original does this too. The port writes no autosave on that map. Load an earlier autosave or a manual slot.
- In some story scenes, the game freezes if a monster blocks the way. The original does this too. Set "Let stuck cutscenes continue" to on in the settings page.

## Changelog

### 0.1.24 (2027-01-02)
- Reworded the license and About pages: the port code is MIT, and the original assets belong to their owners.

### 0.1.23 (2026-12-29)
- Added Traditional Chinese, Japanese, French, Russian, and Spanish. The game now has seven languages.
- The background music was rendered again.
- Saves are compatible: not confirmed

### 0.1.22 (2026-12-28)
- The title screen shows the version number at the top right.
- The start of the game no longer shows the page about discreet play.
- The portraits and character pictures of HD mode are new.
- You can read and change the gamepad keys on the key page. When a gamepad is connected, you can open the gamepad page.
- The English interface text was reviewed.
- Saves are compatible: not confirmed

### 0.1.21 (2026-12-27)
- The port is complete. From this version, this site offers Windows, macOS, Linux, and Android downloads.
- Added 4 content packs that are off by default: extra gear and items, extra skills, elite monsters, and hard mode.
- Added boss rematches, boss rush, story boss rush, wave challenges, and restrictions.
- Added a bestiary, achievements, and a story recap.
- On a computer, you can play with the mouse only.
- The sound question at the start now shows which key to press.
- The settings page now has categories. "Settings" in the title menu and on the "System" tab opens it. The screen corner has no button now.
- On keyboard and gamepad, the two quick item slots show the key names of the device.
- Reviewed the English text again.
- The English title screen now shows the title in English: "Netherworld Chronicle: The Witch's Tale".
- Fixed problems with music that starts again after a stop, and with its volume.
- Fixed typing when you name the hero.
- Fixed a problem with changing the language while the settings page is open.
- Fixed the hero walking on after you release the mouse button.
- Save compatibility: not confirmed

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
