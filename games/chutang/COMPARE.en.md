# Chronicles of the Early Tang: original and port

[中文](COMPARE.md) · [About the game](INTRO.en.md) · [Controls](README.en.md)

This is an unofficial port, with no connection to the original developer or publisher.

## Original and port

| Aspect | Original | Port | Change |
|---|---|---|---|
| Platforms | Java phones | Web, Windows, Linux (x64 and ARM64), macOS, Android. The Windows, Linux, and Android versions are not tested on real devices | New |
| Picture modes | 240×320, portrait | Classic, widescreen, and high definition. Full screen and scaling | Better |
| Art | Low-resolution pixel art | In high definition, an algorithm makes characters, portraits, and maps 4× larger. Text is sharper | Better |
| Smoothness | Movement in fixed steps | The hero and the camera move more smoothly | Better |
| Sound | MIDI music, no sound effects | The same tunes with a choice of sound sets. New sound effects and separate volumes | Better |
| Controls | Phone keys | Keyboard, gamepad, and touch. You can also play the whole game with the mouse only. You can change the keys and move the touch buttons | New |
| Saves | 3 slots | Also autosave, small pictures, quick save, export, and import | Better |
| Language | Simplified Chinese | Seven languages: Simplified Chinese, Traditional Chinese, English, Japanese, French, Russian and Spanish. The first start follows the system language. AI translated and reviewed the English, Japanese, French, Russian and Spanish, a program converted the Traditional Chinese, and no native speaker checked them. Signs and flags in the scenes stay in Chinese | New |
| Speed and display settings | No speed-up | Up to 4× speed. Text size and contrast settings | New |
| Payment and ads | Paid items by SMS, a trial limit, advertisement pages at start | Paid content is free. The trial limit, the advertisement pages, and the advertisement link are removed. The title menu entry More Games now opens the web page of the porting project | Removed |
| Difficulty | Revival and instant victory cost money | The base numbers do not change. You can select revival, instant victory, level-ups, gold, and a higher level limit without payment | Changed |
| Original bugs | Several bugs | Fixed, see the list below | Fixed |
| New content | None | 12 content packs, all off by default | New |
| Story | Full story | Full story with no paid part. Version 0.20.73 has no record of a full playthrough | Same |

## Added content

This version has 12 content packs. All packs are off by default.

| Content pack | What it adds |
|---|---|
| Elite monsters (精英怪) | 22 stronger wild monsters |
| Champion monsters (统领怪) | 22 wild monsters that are stronger than the elite ones |
| Rare beasts (异兽) | 8 new monsters: 烈风狼, 迷雾术士, 毒刀客, 赤焰狐, 金甲卫, 夜行刺客, 雷法师, 狂刀兵 |
| Fine gear (精制装备) | 28 weapons, armor pieces, and boots |
| Fine trinkets (精制饰品) | 8 accessories |
| Fine medicine (精制药品) | 8 medicines |
| Relics (传说装备) | 11 items that are stronger than the best original items |
| Fine pills (精制丹药) | 7 pills and revival pills |
| Fine charms (精制符丸) | 6 pills and charms that increase attack or defense in battle |
| New skills (新技能) | 6 stronger attack skills |
| New support skills (新辅助技能) | 6 stronger healing skills |
| Tactics skills (战法技能) | 6 skills: attack and defense increase, paralysis, and poison |

To turn on a content pack:

1. Press F10. You can also select Settings in the title menu or in the pause menu.
2. Open the content pack category and turn on the pack.
3. Start a new game.

Before you use content packs:

- Heroes learn the 18 new skills after level 30. The original level limit is 20. First turn on Level cap in the Mall.
- You cannot turn on New skills and New support skills at the same time.
- If Elite monsters and Fine gear are both on, elite monsters drop fine gear.
- If Champion monsters and Relics are both on, champion monsters drop relics.
- The packs add no new maps, quests, or story. The pictures of new monsters are the original pictures in new colors.
- No person has play-tested the difficulty of the packs.

## Fixed original bugs

- Medicine and healing skills are not used up on a character with full health.
- The attack and defense skills of the hero now have an effect.
- 状态恢复 and 解除异常状态 never succeeded before. They now work.
- The effects of 强效利矛 and 坚盾符 now agree with their names.
- The loot page shows the correct quantity.
- Fades cover the full screen. Along a wall, the camera moves in the correct direction.
- Two cases that stopped or broke a battle are fixed.
- Some text errors in the dialogue are corrected.
- The game asks again before it replaces a save.
