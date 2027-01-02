# Hammer of the War God: Darkness Revived

[中文](README.md) · [Introduction and features](INTRO.en.md) · [Original and port](COMPARE.en.md)

This is an unofficial port. It has no connection with the original developer or publisher. The rights to the original belong to their owners.

The game has Simplified Chinese, Traditional Chinese, English, Japanese, French, Russian, and Spanish. The port made all the text except Simplified Chinese, and no native speaker checked it.

Version: 0.4.3

Port status: port complete (2027-01-02). The porting side has not finished the final play test and review.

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
- `zhanshen-0.4.3-web.zip` holds the web files. Put them on a static web server.
- We checked it only in Chrome on a computer. It was not checked on a real phone, Safari, or Firefox.

### Windows

1. Download `zhanshen-0.4.3-windows.zip` and unpack it.
2. Run `zhanshen.exe`.
3. The program is not signed. If SmartScreen shows, click "More info", then "Run anyway".

We did not run it on a Windows computer before this release.

### macOS

1. Download `zhanshen-0.4.3-macos.zip` and unpack it.
2. Open the app.
3. The app is not signed or notarized. If macOS blocks it, open "System Settings", then "Privacy & Security", and click "Open Anyway".

It supports Intel (macOS 10.13 or later) and Apple silicon (macOS 11 or later). It started on one Mac when it was built. The first launch after a download was not tested.

### Linux

Select the package for your processor.

1. For x64 (Intel, AMD), download `zhanshen-0.4.3-linux.zip`. For ARM64, download `zhanshen-0.4.3-linux_arm64.zip`.
2. Unpack it.
3. Run `./zhanshen.x86_64`. For ARM64, run `./zhanshen.arm64`.
4. The program is not signed. If it does not start, add the execute permission with `chmod +x`.

We did not play it on a Linux desktop before this release.

### Android

1. Download `zhanshen-0.4.3-android.apk`.
2. When the system asks, allow apps from unknown sources.
3. Install it.

You need Android 7.0 or later. A debug key signs the package. If the key changes later, you must remove the old version first. This also removes the saves, so export them first.

This version was not tested on a real device. There is no iOS package.

## Controls

| Action | Keyboard | Gamepad | Touch |
|---|---|---|---|
| Move | Arrow keys, W A S D, 2 4 6 8 | D-pad, left stick | Direction pad |
| Attack, talk, confirm | Space, Z, J, Enter, 5 | A (bottom button) | "攻击" (attack) |
| Open the game menu | M | Start | "菜单" (menu) |
| Back, open or close the menu, skip a dialogue | Esc, X, Backspace | B | "返回" (back) |
| Change weapon | L, 1 | X (left button) | "武器" (weapon) |
| Use skill | K, 3 | Y (top button) | "技能" (skill) |
| Quick item 7 | 7 | Left shoulder | "7" |
| Quick item * | Q, * | Right shoulder | "*" |
| Quick item 0 | 0 | Left stick button | "0" |
| Quick item 9 | 9 | Right stick button | "9" |
| Quick item # | E, # | Back / Select | "#" |
| Game speed (1× to 4×) | Tab | Right trigger | Fast-forward button |
| Settings page of the port | F10 | Left trigger | "游戏设置" in the menu |
| Key settings | F2 | From the settings page | From the settings page |
| Save list | F6 | From the settings page | From the settings page |
| Quick save | F5 | None | None |
| Quick load (press two times) | F9 | None | None |
| Full screen | F11 | None | None |

- In the game menu, press left or right to change the page: status, bag, equipment upgrade, quest, system.
- At start, the game asks if you want music. The confirm key means yes. The back key means no. On a touch screen, "攻击" means yes and "返回" means no.
- On the logo, story, and pause screens, press any key to continue.
- "更多游戏" (more games) in the title menu shows the address of the web site of this porting project. Press confirm to open it.
- You can change the keys, the gamepad buttons, and the two triggers on the key settings page. The table shows the defaults.
- Mouse: hold the left button to walk toward the pointer. Right-click, or click the hero, to attack and talk. In a menu, one click moves the cursor and a second click confirms. Right-click goes back. Click the bottom bar to change weapons, use items and skills, or open the menu. At the music question, the bottom left corner means yes and the bottom right corner means no.

## Settings page of the port

Press F10, or select "游戏设置" (game settings) in the title menu or on the system page of the game menu. The first page lists the groups: display, sound, controls, game, saves, and about and licenses.

| Item | Content |
|---|---|
| Text size | Text on the pages of the port: standard, large, extra large |
| Touch controls | Automatic, on, off. When on, the settings page also has an entry for the virtual keys: size, opacity, left-handed mode, and vibration |
| Game speed | 1× to 4× |
| Key repeat in menus | Off by default |
| Fixes for the freeze at a map change and for the closed exits late in the game | On by default |
| Autosave at a map change, timed autosave | Off by default |
| High contrast | Off by default |
| Tap to walk | Off by default. When on, press a direction once and the hero keeps walking |
| Several keys at the same time | On by default |
| Automatic attack | Off by default. When on, press confirm once to attack again and again, and press it again to stop |
| Sound | Mute, music volume |
| Display | Scaling, full screen, widescreen, clear text, high-definition textures |
| Saves | Load and save. You can import a save of the original. You can export and import the save file of this game |
| Key settings | Keyboard and gamepad |
| About and licenses | Version, original developer, and license texts |

Difficulty, challenge mode and records are under "Gameplay". Change the language on the first page of the settings.

## Saves

- The save point of the original still works. Go to the statue in the first village and press the attack key. The game saves to slot 1 and replaces the old progress there without a question.
- The port lets you save at any time: press F6 and select a slot. To replace a save, press a second time to confirm. Use slot 2 or 3 for manual saves.
- You cannot save in the prologue, before some story events, or while there is a boss to fight. The save page shows the reason.
- To load, press F6 on the title screen and select a slot. During play, press F6 and then select "转到读取" (go to load).
- To import a save of the original, select "导入原版存档" (import original save) on the save page. Select a slot. Then select the three record files at the same time. Their names start with cat2, HeroBag, and fast.
- Quick save: press F5. To load it, press F9 two times. In the browser, F5 was tried only in a headless Chrome. If F5 reloads the page, save with F6.
- The browser version keeps saves in this browser. If you clear the browser data, you lose them.
- To move or back up a save, select "导出存档文件" (export save file) on the load page. The browser downloads a file. In the other place, select "导入存档文件" (import save file).

## Known problems

- **The east exit of Ross village.** This occurs before the quest is done. If you attack toward the exit and then walk on, the hero can go off the map. He cannot walk back. Load a save to return.
- Gamepads, touch screens, and phone browsers are not tested on real devices.
- Nobody has listened to the sound.

## Changelog

### 0.4.3 (2027-01-02)
- Fixed a see-through box over the top of the title screen and main menu with HD textures.
- Fixed the distorted copyright text on the title picture with HD textures.
- Reworded the license and About pages: the port code is MIT, and the original assets belong to their owners.

### 0.4.2 (2027-01-02)
- HD textures use a new upscaling method. AI upscaling redid 9 illustrations and 13 portraits.
- Added a launch screen and a privacy policy under About.
- Fixed Spanish and Russian pages at large text sizes, and text that did not darken in fades.
- Fixed the level-up icon that jumped with smooth motion, and on-screen keys that missed or stuck.
- Added downloads for Windows, macOS, Linux, and Android.

### 0.4.0 (2027-01-01)
- The game text is now also in Traditional Chinese, English, Japanese, French, Spanish and Russian. Change it on the settings page.
- Two more difficulty levels, Hard and Extreme. The original level is the default.
- Challenge mode: boss rematches, boss runs, waves and limits.
- Pages for the bestiary, achievements and story.

### 0.3.0 (2026-12-29)
- On a computer, you can play with the mouse only.
- Key names in messages now match the keyboard, gamepad, or touch screen. The music question shows which key to press.
- The settings are in groups, with a new "about and licenses" page.
- You open the settings from "游戏设置" in the menu. The icon in the corner of the picture is gone.
- New application icon.
- Fixed: problems with loading, two-finger drags, and default keys.
- Saves are compatible: not confirmed

### 0.2.1 (2026-12-26)
- On the load page, you can export a save to a file and import it.
- F5 saves quickly. F9 loads quickly, after two presses.
- New setting: several keys at the same time. On by default.
- New setting: automatic attack. Off by default.
- The large and extra large text is clearer.
- If an autosave fails, the game shows a message.
- Fixed: if the window lost focus while the save page was open, a save could fail.
- Fixed: a save made on the pause page showed the pause page as its small picture.
- Fixed: with tap to walk on, the hero kept walking after you released a key.
- Fixed: the gamepad stick moved the focus while the key settings page waited for a key.
- Fixed: in phone and iPad browsers, the picture could go off the screen, and buttons could cover it or be small.
- In the browser, "退出游戏" (quit) reloads the page. The last picture does not stay.
- The browser version no longer shows a screen reader switch that had no effect.
- Saves are compatible: not confirmed

### 0.2.0 (2026-12-26)
- "More games" is back in the title menu. It opens the web site of this porting project.
- When the storage is full, the saves and settings that you have stay as they are.
- The buttons are larger in the web version on phones.
- On some phone screens, the arrow keys could not reach the "default" button on the key settings page. This is corrected.
- New package for Linux ARM64.
- Saves are compatible: not confirmed

### 0.1.14 (2026-12-25)
- New settings: high contrast, tap to walk, and screen reader. Off by default.
- New setting: fix for the closed exits late in the game. On by default.
- You can change the two gamepad triggers.
- Web: a save is no longer lost when you reload or close the page immediately.
- You can no longer save while there is a boss to fight. This stops a load from skipping the boss.
- A load no longer replaces the autosave immediately. The settings page closes after a load.
- On the key settings page, the "default" button of one action no longer takes the last key of a different action.
- Touch: buttons react more reliably, also on a page that has just opened.
- In a phone browser and on an iPad, you can return to the settings page after you turn touch controls off.
- In left-handed mode, the number item keys keep their order.
- The gear icon no longer covers the game picture.
- Keys act on dialog text in the same way as in the original.
- Saves are compatible: not confirmed

### 0.1.13 (2026-12-25)
- New setting: high-definition textures. Off by default.
- The position of the touch keys in the web version is corrected.
- Saves are compatible: not confirmed

### 0.1.12 (2026-12-24)
- New widescreen view and clear text.

### 0.1.11 (2026-12-24)
- Any key closes the pause page, the logo animation, and the story pages.
- The web version pauses when its window loses focus.

### 0.1.8 to 0.1.10 (2026-12-24)
- The menu pages fit on the screen and work with a gamepad.
- The screen shake now matches the original.
- The save page shows why you cannot save.
- The key that resumes the game no longer also acts in the game.

### 0.1.6 to 0.1.7 (2026-12-23 to 2026-12-24)
- New music rendering. You can mute and set the music volume. The game has no sound effects.
- Battle, dialog, shop, and screens passed the port checks.
- You can change the keys for keyboard, gamepad, and touch.
- You can import a save of the original game.
- The order of the shop pop-up windows is corrected.

### 0.1.5 (2026-12-22)
- An automatic test played from the title to the ending.
- Differences between the picture and the original are corrected.
- The packages include the full text of the third-party licenses.

### 0.1.0 to 0.1.4 (2026-12-21)
- First packages. The web version came first, then the other platforms and the application icon.

## Third-party licenses

Godot (MIT), the fonts Fusion Pixel and LXGW WenKai (SIL Open Font License 1.1), and music rendered with the GeneralUser GS sound bank. The game files include the full license texts.
