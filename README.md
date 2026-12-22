# Tamagotchi English menu patches

Play **Morino (Forest)**, **Umino (Ocean)** and **Angelgotch (Angel)** in English on [TamaNest](https://github.com/WavieGotchi/TamaNest). All three patches work with the original Japanese ROMs and keep the Japanese characters and gameplay intact.

[**Open the English ROM patcher →**](https://www.no-carrier.com/tamagotchi/)

## Play on TamaNest

1. Back up the `saves/` folder on your microSD card. If you're using an older version of TamaNest, follow the [update instructions](https://github.com/WavieGotchi/TamaNest).
2. Extract your original Japanese `.bin` file if it's zipped. Each supported ROM is 16 KB (16,384 bytes).
3. Drop the file into the [web patcher](https://www.no-carrier.com/tamagotchi/). It checks the SHA-256 checksum, identifies the model and downloads an English copy. Your ROM stays on your device and the original file is unchanged.
4. Copy the downloaded `.bin` file to the `roms/` folder on your microSD card. The `.ips` file is only for manual patching.
5. Start TamaNest and choose your game under **CLASSIC TMGC**.

**Seeing MOD instead of EN?** Both labels are normal. TamaNest uses the filename to label patched games. You can keep the downloaded name or use the `_EN.bin` naming convention below.

| Game | Patcher download | Optional name for EN |
| --- | --- | --- |
| Morino | `Morino-English.bin` | `TamagotchiMorino_EN.bin` |
| Umino | `Umino-English.bin` | `TamagotchiUmino_EN.bin` |
| Angelgotch | `Angel-English.bin` | `TamagotchiAngel_EN.bin` |

All three translations have been tested on TamaNest. TamaNest lists English patch support as beta. Full life cycles and original Bandai hardware remain unverified.

## IPS downloads and translated menus

| Device | IPS patch | Japanese / English comparison | Changes |
| --- | --- | --- | --- |
| Morino (Forest) | [Download IPS](patches/Morino-English.ips) | [Morino screens](images/Morino-Menu-Comparison.png) | HUNGER, MOOD, ON, OFF, SIZE, YR |
| Umino (Ocean) | [Download IPS](patches/Umino-English.ips) | [Umino screens](images/Umino-Menu-Comparison.png) | MEAL, SNACK, HUNGER, MOOD, MANNERS, H2O, ON, OFF, YR, BATT |
| Angel | [Download IPS](patches/Angel-English.ips) | [Angel screens](images/Angel-Menu-Comparison.png) | DEEDS, HUNGER, EFFORT, PIE, CHOCO, ON, OFF, D |

## Other ways to patch

**Offline browser** · Download [index.html](tamagotchi/index.html) using **Download raw file** on GitHub. Open it in a modern browser. All three patches are included.

**IPS** · Download the matching patch above and apply it once to a copy of your original Japanese dump. Check the SHA-256 in [builds.json](builds.json) to confirm the revision. On macOS, run `shasum -a 256 "your-file.bin"`.

**Python 3** · From the repository directory, run the following command with your own input path.

```sh
python3 apply.py "/path/to/TamagotchiMorino.bin"
```

The script uses only the standard library. It identifies all three models, checks the source, patch and output hashes, and writes a new file beside the input. Use `-o` to choose a different destination.

## Japanese and English menus

The Japanese screens are on the left. The English screens are on the right. Rows labeled **ROM graphics** group symbols for reference.

### Morino

The food menu uses pictures. The SIZE capture comes from a temporary build that unlocks the adult Kabutotchi screen early. The downloadable patch keeps the original unlock condition.

![Morino Japanese and English screens](images/Morino-Menu-Comparison.png)

### Umino

H2O shows water quality. The low-battery routine was triggered directly to verify BATT.

![Umino Japanese and English screens](images/Umino-Menu-Comparison.png)

### Angel

D counts days. TP is the original power indicator. CHOCO means chocolate. The farewell routine was triggered directly to check the original “Thanks!” message.

![Angel Japanese and English screens](images/Angel-Menu-Comparison.png)

## How the translations were made

### Locate the lettering

The starting point was the Japanese-to-English data in Gunther’s P1/P2 ROM patcher. Its before-and-after bytes provided examples of Japanese kana, English lettering, and menu terminology. The three later models use the Epson E0C6S48 and store text at different addresses. The P1/P2 patches served as references. Each new patch was built directly against its own Japanese dump.

In these dumps, a 12-bit instruction occupies a big-endian 16-bit word. Many graphics appear as runs of LBPX instructions ending in RETD. Their low bytes encode vertical columns of eight pixels. TamaTool's sprite export and a small custom decoder made those columns visible. For example, the eight columns for お in Morino are `00 64 94 7E 14 94 62 04`.

### Trace the menu and fit English into 32 pixels

A headless harness using [TamaLIB](https://github.com/jcrona/tamalib) simulated button presses, logged instruction addresses and captured LCD pixels. This connected the visible words with the code that selects and draws them. Shared kana made a simple letter-for-letter swap unreliable. English labels were drawn as pixel columns and split into reusable pieces.

The addresses below are **hexadecimal byte offsets in the input files**. Divide by two to get the corresponding CPU word addresses.

| Device | Implementation |
| --- | --- |
| Morino | Reused eight graphics slots at `0x3C80–0x3CFF`. Reordered the tile IDs for hunger, mood and lights at `0x1162`, `0x116E`, `0x13B4` and `0x13BC`. Replaced the size and age graphics at `0x3D60` and `0x3E10`. |
| Umino | Reworked the text drawing routine at `0x3BDA` and added a jump table at `0x29C0` for variable-width fragments. For example, MANNERS uses M + ANN + ER + S. HUNGER reuses ER. This made room for the full P1/P2 wording. |
| Angel | Replaced selected graphics in the table beginning at `0x3A00` and changed five menu selection bytes. The original TP indicator and Thanks! message remain intact. D means days and CHOCO means chocolate. |

### Build and verify

Each IPS file was generated by comparing the Japanese and translated bytes, grouping nearby edits into literal IPS records. Reapplying all three patches produced byte-for-byte matches with the English ROMs. The English images also passed a TamaTool graphics export and unchanged reimport check.

| Device | IPS records | Bytes changed in ROM | IPS size |
| --- | ---: | ---: | ---: |
| Morino | 7 | 92 | 242 bytes |
| Umino | 12 | 218 | 396 bytes |
| Angel | 15 | 135 | 352 bytes |

## Credits

English patches and web patcher by **NO CARRIER**.

Thanks to **Gunther**, whose P1/P2 ROM patcher inspired this project, to [WavieGotchi](https://github.com/WavieGotchi/TamaNest) for TamaNest, and to Jean-Christophe Rona and contributors for [TamaLIB](https://github.com/jcrona/tamalib) and [TamaTool](https://github.com/jcrona/tamatool). ChatGPT assisted with ROM analysis, lettering, patch generation and emulator testing.

## License

The [MIT License](LICENSE) covers the original patcher code, documentation and original contributions to the IPS patches in this repository. If you redistribute copies or substantial portions of this work, include the copyright and license notices.

Bandai and other rights holders retain their rights to the original firmware, game graphics, trademarks and other third-party material, including material shown in the comparison images. This license grants no rights to that material.

This is an independent fan project unaffiliated with Bandai.
