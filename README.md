# Tamagotchi English menu patches

English menus for six vintage Japanese Tamagotchi releases. Start with an original Japanese 16 KB ROM. The patcher identifies the model by SHA-256, applies its IPS patch locally and verifies the English copy before downloading it. Your original file stays unchanged.

**[Open the web patcher](https://www.no-carrier.com/tamagotchi/)** · [Download the offline patcher](tamagotchi/index.html) · [Check ROM and patch hashes](builds.json)

| Model | IPS download | Compare screens | Selected labels |
| --- | --- | --- | --- |
| Angelgotch | [Angel](patches/Angel-English.ips) | [Angel screens](images/Angel-Menu-Comparison.png) | DEEDS, HUNGRY, EFFORT, PIE, CANDY, AP, YR |
| Morino (Forest) | [Morino](patches/Morino-English.ips) | [Morino screens](images/Morino-Menu-Comparison.png) | HUNGRY, HAPPY, SIZE, YR |
| Umino (Ocean) | [Umino](patches/Umino-English.ips) | [Umino screens](images/Umino-Menu-Comparison.png) | QUALITY, HUNGRY, HAPPY, DISCIPLINE, MEAL, SNACK |
| Mothra | [Mothra](patches/Mothra-English.ips) | [Mothra screens](images/Mothra-Menu-Comparison.png) | HUNGRY, HAPPY, JUSTICE, MEAL, SNACK |
| Genjintch | [Genjintch](patches/Genjintch-English.ips) | [Genjintch screens](images/Genjintch-Menu-Comparison.png) | HUNGRY, HAPPY, EVOLVE, MEAL, SNACK |
| TamaOtch | [TamaOtch](patches/TamaOtch-English.ips) | [TamaOtch screens](images/TamaOtch-Menu-Comparison.png) | DISCIPLINE, HUNGRY, HAPPY, PRACTICE, MAIL, AD-LIB, DANCE, ACT |

## Play on TamaNest

1. Back up the microSD card’s `saves/` folder. Extract the Japanese `.bin` if it’s in a ZIP.
2. Choose or drop one original file in the [patcher](https://www.no-carrier.com/tamagotchi/). To update an older English copy, start again from the Japanese original.
3. Copy the downloaded English `.bin` to `roms/` on the card. Choose the game under **CLASSIC TMGC**.
4. If the game appears as **MOD**, you can use an `_EN.bin` filename such as `TamagotchiMorino_EN.bin` for the **EN** label. See the [TamaNest guide](https://github.com/WavieGotchi/TamaNest) for current controls and beta patch support.

## Patch offline

- **Browser** — Open [index.html](tamagotchi/index.html) on GitHub, choose **Download raw file**, then open the saved file in a modern browser. It contains all six patches.
- **IPS** — Use an IPS utility to apply the matching patch once to a copy of the Japanese ROM. The [manifest](builds.json) lists SHA-256 hashes for the Japanese source, the IPS patch and the English output.
- **Python 3** — Download the repository and run the following command from its top folder. The script verifies all three hashes and writes a new file beside the original. Use `-o` to specify a new output path.

```sh
python3 apply.py "/path/to/TamagotchiMorino.bin"
```

## Japanese and English screens

The comparisons pair Japanese screens on the left with English screens on the right. **ROM graphics** rows group related symbols for reference. Some rare displays were captured by calling the drawing routine directly.

### Angelgotch

The English Angel uses DEEDS and EFFORT for two different meters. CANDY follows the US menu wording for チョコ. AP and YR follow the same reference. The Japanese game still determines when age and power change. The original “Thanks!” message remains intact.

![Angelgotch menu comparison](images/Angel-Menu-Comparison.png)

### Morino

Food choices use pictures. The adult SIZE screen was captured with a temporary test build. The downloadable patch keeps the original unlock condition.

![Morino menu comparison](images/Morino-Menu-Comparison.png)

### Umino

QUALITY measures water quality. DISCIPLINE fills all 32 columns above its meter. The low-battery lettering was checked by calling its routine directly.

![Umino menu comparison](images/Umino-Menu-Comparison.png)

### Mothra

せいぎ means justice. The JUSTICE meter keeps that theme. D counts days and the original t indicates tons.

![Mothra menu comparison](images/Mothra-Menu-Comparison.png)

### Genjintch

EVOLVE labels the evolution meter (しんか). D counts days and kg replaces キロ. Both this sheet and Mothra’s show the battery lettering drawn in isolation.

![Genjintch menu comparison](images/Genjintch-Menu-Comparison.png)

### TamaOtch

PRACTICE tracks rehearsal progress across AD-LIB, DANCE and ACT. Scroll past MEAL and SNACK to find MAIL, a fan letter. The alternate greeting was triggered in a temporary build. The retirement and battery rows show isolated graphics.

![TamaOtch menu comparison](images/TamaOtch-Menu-Comparison.png)

## How the patches work

The ROMs store many labels as instructions that draw eight-pixel columns. TamaTool graphics exports helped locate the shapes. A headless TamaLIB harness replayed button presses and traced the instructions behind each screen. That made it possible to identify shared graphics and check the space available for English lettering on a 32 × 16 LCD.

Angel and Morino reuse graphics slots. Umino shares letters between menus. Mothra and Genjintch pack whole labels into a shared drawing area. TamaOtch builds words from reusable letter routines, including letters shared by the greeting and light switch.

Each IPS stores the differences between an original dump and its English build. The browser and Python patchers were checked against all six expected outputs. The menu checks used TamaLIB. Full life cycles, physical hardware and these exact revisions on TamaNest still need testing.

## Credits

English patches and web patcher by **NO CARRIER**. Thanks to **Gunther** for the P1/P2 ROM patcher that inspired this project, Jean-Christophe Rona and contributors for [TamaLIB](https://github.com/jcrona/tamalib) and [TamaTool](https://github.com/jcrona/tamatool), and [WavieGotchi](https://github.com/WavieGotchi/TamaNest) for TamaNest. The [Bladeagotchi instructions](https://bladesplace.id.au/bladeagotchi/tamaotch/tamaotch-instructions.html) helped identify TamaOtch’s rehearsal and fan mail screens. ChatGPT assisted with ROM analysis, lettering, patch generation and emulator testing.

The [MIT License](LICENSE) covers original code, documentation and original contributions to the patches. Original firmware, graphics, trademarks and other third-party material remain the property of their respective owners.

Independent fan project unaffiliated with Bandai.
