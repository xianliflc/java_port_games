# Netherworld Chronicle: The Witch's Tale: original and port

[中文](COMPARE.md) · [About the game](INTRO.en.md) · [Controls](README.en.md)

This is an unofficial port, with no connection to the original developer or publisher.

## Original and port

| Aspect | Original | Port | Change |
|---|---|---|---|
| Platforms | Java phones | Web, Windows, Linux (x64 and ARM64), macOS, Android. The Windows, Linux, and Android versions are not tested on real devices | New |
| Picture | 240×320 pixel art | The same as the original by default. Optional widescreen (you see more of the map) and HD (widescreen view, 4× art, outline font). Scaling and full screen | Better |
| Smoothness | 12 logic steps per second | The same game speed. "Smooth motion" is on by default and draws frames between two steps | Better |
| Sound | 1 music track and 1 hit sound | The same two. The sound is synthesized by computer, so it sounds different. A SoundFont option for the music. Separate volume for music and sound effects | Changed |
| Controls | Phone keys | Keyboard, gamepad, and touch. On a computer, you can also play with the mouse only. Key changes, touch button layout, and tap to walk | New |
| Saves | The original record. Quick Save cost money | The original continue option stays. Also 3 manual slots and 1 autosave slot, with export, import, and delete | Better |
| Language | Simplified Chinese | Simplified and Traditional Chinese, English, Japanese, French, Russian, and Spanish. The port made all but the Simplified Chinese text, and no native speaker checked it | New |
| Speed and settings | No speed-up | 1× to 4× speed, and a slow mode at half speed. A settings page of the port with categories, a controls guide, and the licenses | New |
| Payment | Payment messages with prices | All free. No prices, no telephone numbers, no SMS | Removed |
| Difficulty | Original rules | The same rules by default. You can use the former paid items and functions again and again without payment. A hard mode content pack is optional | Changed |
| Original bugs | In some story scenes, monsters block the way and the game freezes. A save made on one map cannot be loaded | With "Let stuck cutscenes continue" on, the scene continues (off by default). That save can be loaded | Fixed |
| New content | None | 4 content packs that are off by default, plus challenges, a bestiary, achievements, and a story recap. No new levels or maps | New |
| Story | Complete story | Complete story. Automated play with keys only reached the ending. No record of a full play by a person | Same |

## Added functions

This version adds no levels or maps. It adds the content and functions below. You turn them on or change them on the settings page of the port. Press F10, or use "Settings" in a menu.

### Content packs

All are off by default. A switch takes effect from the next new game. No person played this content fully.

- Extra gear and items: 9 pieces of equipment and 4 healing items.
- Extra skills: 3 active skills below the skill tree.
- Elite monsters: some wild monsters become stronger elites, with more reward.
- Hard mode: monsters hit harder, and you get more experience and gold. There is no revival on the spot.

### Challenges and records

- Boss rematches, boss rush, and story boss rush. They open after you fight those bosses.
- Dark Arena and wave challenges. They open after the ending.
- You can add a restriction: time limit, no potions, or no skills. Challenges give no reward and do not change your save.
- A bestiary, achievements, and a story recap.

### Functions


- Picture: classic, widescreen, and HD. Classic is the default. Widescreen and HD show more of the map only in a wide window.
- The HD art is the original art made 4 times larger. The outlines are smoother, with no new detail.
- Scaling, full screen, smooth motion, high contrast, and the text size of the pages of the port.
- 3 manual save slots and 1 autosave slot, with small pictures. You can export, import, and delete saves.
- On a computer, you can play with the mouse only.
- Game speed from 1× to 4×. Slow mode is half speed, off by default.
- Auto-attack: tap the attack button to start it, tap again to stop it. Off by default.
- A frame rate limit: device, 60, or 30.
- Key changes for keyboard and gamepad. Position, size, and opacity of the touch buttons.
- Tap to walk, key repeat in menus, and more than one key at the same time. All three are off by default.
- A SoundFont option for the music. Separate volume for music and sound effects.
- The web version pauses and saves if the window loses focus.
- Six more languages. On the first start the game uses the system language. You can change it on the settings page.
- "More Games" in the title menu opens the web page of this porting project.

## Fixed bugs of the original

- In some story scenes, the original stops if a monster blocks the way. By default the port does the same. Set "Let stuck cutscenes continue" to on. Then the scene continues after about 10 seconds. The check for this release did not reach such a scene.
- On one map late in the game, the original cannot load a save made there. It stops on the loading screen. The port can load it. The check for this release did not reach this map.
