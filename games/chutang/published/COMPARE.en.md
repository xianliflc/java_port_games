# Chronicles of the Early Tang: original and port

[中文](COMPARE.md) · [About the game](INTRO.en.md) · [Controls](README.en.md)

This is an unofficial port, with no connection to the original developer or publisher.

## Original and port

| Aspect | Original | Port | Change |
|---|---|---|---|
| Platforms | Java phones | Web, Windows, Linux, macOS, Android. The Windows, Linux, and Android versions are not tested on real devices | New |
| Picture modes | 240×320, portrait | Classic, widescreen, and high definition. Full screen and scaling | Better |
| Art | Low-resolution pixel art | In high definition, an algorithm makes characters, portraits, and maps 4× larger. Text is sharper | Better |
| Smoothness | Movement in fixed steps | The hero and the camera move more smoothly | Better |
| Sound | MIDI music, no sound effects | The same tunes with a choice of sound sets. New sound effects and separate volumes | Better |
| Controls | Phone keys | Keyboard, gamepad, and touch. You can change the keys and tap to walk. You can move the touch buttons and click the title menu | New |
| Saves | 3 slots | Also autosave, small pictures, quick save, export, and import | Better |
| Language | Simplified Chinese | Simplified Chinese and English. AI translated the English, and no person proofread it. Signs and flags in the scenes stay in Chinese | New |
| Speed and display settings | No speed-up | Up to 4× speed. Text size and contrast settings | New |
| Payment and ads | Paid items by SMS, a trial limit, advertisement pages at start | Paid content is free. The trial limit, the advertisement pages, and the advertisement link are removed | Removed |
| Difficulty | Revival and instant victory cost money | The base numbers do not change. You can select revival, instant victory, level-ups, gold, and a higher level limit without payment | Changed |
| Original bugs | Several bugs | Fixed, see the list below | Fixed |
| New content | None | 12 content packs, all off by default | New |
| Story | Full story | Full story with no paid part. Version 0.20.69 has no record of a full playthrough | Same |

## Added content

This version has 12 content packs. All packs are off by default.

| Content pack | What it adds |
|---|---|
| 精英怪 (elite monsters) | 22 stronger wild monsters |
| 统领怪 (champion monsters) | 22 wild monsters that are stronger than the elite ones |
| 异兽 (rare beasts) | 8 new monsters: 烈风狼, 迷雾术士, 毒刀客, 赤焰狐, 金甲卫, 夜行刺客, 雷法师, 狂刀兵 |
| 精制装备 (fine gear) | 28 weapons, armor pieces, and boots |
| 精制饰品 (fine trinkets) | 8 accessories |
| 精制药品 (fine medicine) | 8 medicines |
| 传说装备 (relics) | 11 items that are stronger than the best original items |
| 精制丹药 (fine pills) | 7 pills and revival pills |
| 精制符丸 (fine charms) | 6 pills and charms that increase attack or defense in battle |
| 新技能 (new skills) | 6 stronger attack skills |
| 新辅助技能 (new support skills) | 6 stronger healing skills |
| 战法技能 (tactics skills) | 6 skills: attack and defense increase, paralysis, and poison |

To turn on a content pack:

1. Press F10, or select 设置 (settings) in the title menu.
2. Turn on the pack.
3. Start a new game.

Before you use content packs:

- Heroes learn the 18 new skills after level 30. The original level limit is 20. First turn on 突破等级上限 (higher level limit) in the 商城 (shop).
- You cannot turn on 新技能 and 新辅助技能 at the same time.
- If 精英怪 and 精制装备 are both on, elite monsters drop fine gear.
- If 统领怪 and 传说装备 are both on, champion monsters drop relics.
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
