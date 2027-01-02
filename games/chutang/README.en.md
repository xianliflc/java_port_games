# Chronicles of the Early Tang

[中文](README.md) · [Introduction and features](INTRO.en.md) · [Original and port](COMPARE.en.md)

This is an unofficial port. It has no connection with the original developer or publisher. The rights to the original belong to their owners.

The original title is 初唐风云录. The English title is the one that the game shows in its English interface.

Version: 0.20.75

## Screenshots

![Title screen](screenshots/en/1-title.png)
![Map](screenshots/en/2-map.png)
![Battle](screenshots/en/3-battle.png)
![Menu](screenshots/en/4-menu.png)

## Controls

| Action | Keyboard | Gamepad | Touch |
|---|---|---|---|
| Move, select | Arrow keys, W A S D | D-pad, stick | Left direction pad |
| Confirm, talk | Enter, Space, Z | A, Start | OK |
| Back | Esc, X, Backspace | B | Back |
| Game menu (on a map) | Esc, X, Backspace | B | Back |
| Pause menu (on a map) | Enter, Space, Z | A, Start | OK |
| Speed up | Tab | Right shoulder button | » |
| Port settings | F10 | — | — |
| Quick save, quick load | F5, F9 | — | — |
| Save list | F6 | — | — |
| Picture mode, smooth movement, full screen | F1, F2, F11 | — | — |
| Revive in battle | 7 | Set it in the key settings | Revive |
| Instant victory in battle | 9 | Set it in the key settings | The sixth command |

You can change the keyboard keys and gamepad buttons in the settings. The gamepad and touch controls are not tested on real hardware.

You can also open the settings without F10. Select Settings in the title menu, or in the pause menu.

You can play the whole game with the mouse only:

- Walk: hold the left button to walk toward the pointer. The hero stops when the pointer is on the hero.
- Speak, or open the pause menu: click a character, right-click, or click the lower left corner.
- Open the game menu: click the lower right corner.
- Menus: click a row to move the cursor, then click it again to confirm. Right-click goes back. The wheel moves the cursor.
- In battle, if free revival is available, click a fallen companion to revive them.

On the first start, the game follows the system language. The game has Simplified Chinese, Traditional Chinese, English, Japanese, French, Russian and Spanish. Other system languages show English. A language that you select in the settings has priority.

The title menu entry More Games opens the web page of this porting project.

## Download and install

Get the packages from the top of the game web page, or from the GitHub release page. The release page also has `SHA256SUMS.txt`, to check a downloaded file.

### Web browser

- Play in the browser. You do not install anything. The browser must support WebGL2. Sound starts after your first click.
- Saves stay in this browser only. If you clear the browser data, you lose them. Another browser or device does not have them.
- To back up a save, select Export save file on the load page. To put it back, select Import save file.
- `chutang-0.20.75-web.zip` has the files of the web version. Put them on a static web server.
- It was checked only in Chrome on a computer. It is not tested on a real phone, in Safari, or in Firefox.

### Windows

1. Download `chutang-0.20.75-windows.zip` and unzip it.
2. Start `chutang.exe`.
3. The program is not signed. If SmartScreen stops it, click More info, then Run anyway.

This version was never run on Windows.

### macOS

1. Download `chutang-0.20.75-macos.zip` and unzip it.
2. Open the app.
3. The app is not signed or notarized. If macOS blocks it, open System Settings, then Privacy & Security, then Open Anyway.

It works on Intel (macOS 10.13 or later) and Apple chips (macOS 11 or later). It was started on one Mac when the package was made. The first start of a downloaded copy is not tested.

### Linux

Select the package for your processor.

1. For x64 (Intel, AMD), download `chutang-0.20.75-linux.zip`. For ARM64, download `chutang-0.20.75-linux_arm64.zip`.
2. Unzip it.
3. Run `./chutang.x86_64`. For ARM64, run `./chutang.arm64`.
4. The program is not signed. If it does not start, use `chmod +x` to make the file executable.

No person played this version on a Linux desktop. The ARM64 version was never run on a real ARM device.

### Android

1. Download `chutang-0.20.75-android.apk`.
2. Allow apps from unknown sources when the system asks.
3. Install it.

It needs Android 7.0 or later. A debug key signs the package. If a later version has a new key, you must uninstall the old one first. That deletes your saves, so export them first.

This version passed the automated tests on an Android emulator. It is not tested on a real device.

## Known problems

- In the web version, Import Original Save cannot select a file on your computer. The window is larger than the screen. Press "Cancel" to close it.
- In the web version, the screen freezes after you select Quit Game. Reload the page to start again.

## Changelog

### 0.20.75 (2027-01-02)
- Reworded the license and About pages: the port code is MIT, and the original assets belong to their owners.

### 0.20.73 (2026-12-29)
- The game now has Japanese, French, Russian, Spanish and Traditional Chinese, so it has seven languages.
- AI translated and reviewed the Japanese, French, Russian and Spanish. A program converted the Traditional Chinese. No native speaker checked them.
- The porting project did not run its full release checks this time.
- Saves are compatible: not confirmed

### 0.20.72 (2026-12-27)

- You can play the whole game with the mouse only. You can click the "✓" and "✕" marks on menu pages. Right-click goes back on port pages.
- There is one settings entry: the settings item of the original menu opens the port settings. The screen corner has no settings button now.
- The settings page has categories.
- When you can first walk in a new game, the game shows the controls. The key list in Help has one key on each line.
- Key names on screen follow the input device that you use.
- Fixed black bars in an 800×500 window, buttons over the picture on screens with a notch, and missing characters on the content pack page.
- A second model reviewed the English text. No native speaker checked it.
- Saves are compatible: not confirmed

### 0.20.71 (2026-12-26)

- On the first start, the game follows the system language: Chinese on a Chinese system, English on all others. A selected language has priority.
- In the Chinese title menu, the sound settings entry now has the name Settings.
- The title menu entry More Games opens the web page of this porting project.
- There is a new Linux ARM64 version. The earlier Linux version is the x64 version.
- Saves are compatible: not confirmed

### 0.20.70 (2026-12-25)

- The About page shows the full texts of the third-party licenses.
- In the web version, the touch buttons no longer move into the picture.
- The key settings page is no longer wider than the screen.
- A gamepad can press the buttons on the pages that the port adds. This is not tested with a real gamepad.
- In high definition, text no longer turns into white blocks from time to time.
- Saves are compatible: not confirmed

### 0.20.69 (2026-12-19)

- If you press F11 two times quickly, the window no longer stays in full screen.
- Saves are compatible: not confirmed

## Third-party licenses

The package uses the Godot engine (MIT) and its components, the Fusion Pixel and LXGW WenKai fonts (SIL OFL 1.1), the GeneralUser GS sound bank, and some runtime libraries. The full texts are in the game: select About in the title menu.
