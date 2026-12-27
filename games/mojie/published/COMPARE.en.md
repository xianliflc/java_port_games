# Netherworld Chronicle: The Witch's Fate: original and port

[中文](COMPARE.md) · [About the game](INTRO.en.md) · [Controls](README.en.md)

This is an unofficial port, with no connection to the original developer or publisher.

## Original and port

| Aspect | Original | Port | Change |
|---|---|---|---|
| Platforms | Java phones | Computer and phone browsers. Until the port is complete, this site offers only the browser version | New |
| Picture | 240×320 pixel art | The same as the original by default. Optional widescreen (you see more of the map) and HD (widescreen view, 4× art, outline font). Scaling and full screen | Better |
| Smoothness | 12 logic steps per second | The same game speed. "Smooth motion" is on by default and draws frames between two steps | Better |
| Sound | 1 music track and 1 hit sound | The same two. The computer makes the sound, so it sounds different. A SoundFont option for the music. Separate volume for music and sound effects | Changed |
| Controls | Phone keys | Keyboard, gamepad, and touch. Key changes, touch button layout, and tap to walk | New |
| Saves | The original record. Instant save cost money | The original continue option stays. Also 3 manual slots and 1 autosave slot, with export, import, and delete | Better |
| Language | Simplified Chinese | Simplified Chinese and English. The port made the English text, and no native speaker checked it | New |
| Speed and settings | No speed-up | 1× to 4× speed, and a slow mode at half speed. A settings page of the port, with a controls guide and the licenses | New |
| Payment | Payment messages with prices | All free. No prices, no telephone numbers, no SMS | Removed |
| Difficulty | Original rules | The same rules. You can use the former paid items and functions again and again without payment | Changed |
| Original bugs | In some story scenes, monsters block the way and the screen stops. A save made on one map cannot be loaded | With "Let stuck cutscenes continue" on, the scene continues (off by default). That save can be loaded | Fixed |
| New content | None | No new levels, monsters, or equipment | Same |
| State | Complete game | In development. The screens and dialogue are ported, and automated play with keys only reached the ending. No person played the full game | Not done |

## Added functions

This version adds no levels, monsters, or equipment. It adds these functions. You turn them on or change them on the settings page of the port (F10).

- Picture: classic, widescreen, and HD. Classic is the default. Widescreen and HD show more of the map only in a wide window.
- The HD art is the original art made 4 times larger. The outlines are smoother, with no new detail.
- Scaling, full screen, smooth motion, high contrast, and the text size of the pages of the port.
- 3 manual save slots and 1 autosave slot, with small pictures. You can export, import, and delete saves.
- Game speed from 1× to 4×. Slow mode is half speed, off by default.
- Auto-attack: tap the attack button to start it, tap again to stop it. Off by default.
- A frame rate limit: device, 60, or 30.
- Key changes for keyboard and gamepad. Position, size, and opacity of the touch buttons.
- Tap to walk, key repeat in menus, and more than one key at the same time. All three are off by default.
- A SoundFont option for the music. Separate volume for music and sound effects.
- The web version pauses and saves if the window loses focus.
- An English version. On the first start the game uses the system language. You can change it on the settings page.
- "More Games" in the title menu opens the web page of this porting project.

## Fixed bugs of the original

- In some story scenes, the original stops if a monster blocks the way. By default the port does the same. Set "Let stuck cutscenes continue" to on. Then the scene continues after about 10 seconds. The check for this release did not reach such a scene.
- On one late map, the original cannot load a save made there. It stops on the loading screen. The port can load it. The check for this release did not reach this map.
