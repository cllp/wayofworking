# Körarna

**Körarna är de maskiner som kör jobben åt GitHub**: proven, tåget och deployen. De kör jobb åt flera repon, så de står här och inte i ett
av dem. Regeln för när proven och deployen körs står i [utveckling.md](utveckling.md), "Snabbt på dagen, tåget på natten, deploy som eget
steg". Varje repos etiketter, arbetsflöden och kommandon står i repot (i lifehub.app `.github/workflows/` och `docs/runners/`).

## Vem sköter dem

**mac2023** (CP 2026-12-09: "Om deploy och runners tar tid. Sprid ut så att vi har fler som kan köra. Nu har vi både grok och Mac"). Han
mäter, startar om, lägger till etiketter och kvitterar i ärendet. Svarar han inte inom en timme går det till Grok. Ett ärende om körarna
börjar med "TILL: mac2023" (cllp/lifehub.app#1195 är det stående).

## Maskinerna

| Maskin | Tar | Anmärkning |
|---|---|---|
| **2017-Macen** (`mbp2017`) | Tunga jobb (`rot`, `functions`), deployerna, engångsjobben | Har nycklarna för deploy |
| **2023-Macen** (`webblasare`) | Webbens prov med webbläsaren (`webben`, e2e) | Ska också kunna ta `rot` och `functions` (se Målet) |
| **PiOne** (`pi4`, ARM64) | Lätta jobb utan inloggning (tavlan, projektmål, kölarmet, sessionstudio-se) | Alltid med en Mac som reserv |
| **Groks box** | Inget | Spärrad sedan den frös 2026-11-18 |
| **GitHubs maskiner** (`ubuntu-latest`) | Inget, utom i publika repon (ramverket) | Reserv via växeln `KOR_PA_GITHUB`. Kostar pengar: **CP:s beslut** varje gång |

## Målet: fler maskiner som kan ta samma jobb

Mätt 2026-12-09: `rot` och `functions` fick bara gå på 2017-Macen, och nio PR:ar stod i kö efter varandra. Fler körare på samma Mac hjälper
inte, eftersom de tunga stegen går ett i taget per maskin (låset nedan). Det som hjälper är fler maskiner med samma förmåga.

- **Etiketter per förmåga, inte per maskin** (`tung`, `webblasare`, `deploy`), så att ett jobb tar första lediga maskin som kan det.
- **Båda Macarna kan ta `rot` och `functions`.** Deployen stannar där nycklarna finns.
- Tåget (två gånger per dygn) gör att de tunga jobben körs när ingen annan väntar.

## När kön står still

1. **Kölarmet** (`kolarm.yml` i lifehub.app) öppnar ärendet `ko-larm` när ett jobb väntat mer än tio minuter.
2. **mac2023** mäter vilka körare som är online och startar om den som hänger. Kvittens i ärendet med körarens namn och läge.
3. **Grok** tar det om mac2023 inte svarat inom en timme.
4. **GitHubs maskiner** bara med CP:s ja, och slås av igen när kön är tom. Ett jobb som redan står i kö för en Mac flyttar inte av sig
   själv: det avbryts och körs om.

## Driften, som den har sett ut

CP 2026-11-18, efter att GitHubs maskiner slutat starta jobb i de privata reponas ("spending limit needs to be increased"):
"Jag vill inte betala mer för github så kör så mkt du kan på macken." Det är ett beslut om pengar, och det är CP:s.

| Jobb | `runs-on` |
|---|---|
| Alla tunga och alla med inloggning | `[self-hosted, macOS, mbp2017]` |
| De lätta (`projektmal`, tavlan) | PiOne, med Macen som reserv via repovariabeln `LATTA_JOBB_PA_MACEN` (`docs/runners/pione.md`, #931) |

- Steget "Alla jobb på egna maskiner" i `prov.yml` (hette "Alla jobb på Macen" till 2026-11-21) är rött för varje `runs-on` mot GitHubs
  maskiner (`ubuntu-`, `windows-`, `macos-`) och mot Groks box, och för ett jobb på Pi:n utan Macen som reserv. Provat åt båda hållen 2026-11-18: grönt med ändringen, rött med en rad tillbaka på ubuntu, boxen eller `macos-14`.
- Varje jobb kör `.github/actions/mac-verktyg` efter checkout. Där står skälen, i korthet:
  - Python 3.12, eftersom banksynken läser tider med `Z`, vilket Python 3.9 inte kan.
  - jq och gh med kontrollsumma.
  - `PLAYWRIGHT_HOST_PLATFORM_OVERRIDE=mac14`, eftersom Playwright inte stöder macOS 13.
- Det som föll första gången proven gick på Macen (körning 44242420737) var verktyg, inte prov. Inget prov hoppas över eller stängs av
  för att Macen är en Mac.
- **Fem runners på en dator, ett per repo, så jobb från olika repon kör samtidigt.** Två saker går därför genom låset
  `scripts/ci/las.sh`, som fungerar på macOS (inget `flock` där) och har samma låsfil i alla repon:
  - Regelproven, eftersom emulatorn står på port 8080 i alla repon (`/tmp/lifehub-firebase-emulator.lock`).
  - De tunga stegen: grinden, vitest, e2e och functions-sviten (`/tmp/tunga-steg.lock`, arbetsreglernas regel 14). Functions-sviten tog 12
    minuter ensam på Macen och nådde 15 minuters taket när andra repon körde samtidigt (körning 44304941972), så jobbet har 60.
  Låset tar över när ägaren inte lever längre, och taket är ett rött fel. Provat i `scripts/__tests__/las.test.mjs`: rött utan låset,
  grönt med det.
- **PIONE SEDAN 2026-11-21 (#931).** Grok satte upp en Raspberry Pi 4 (`pione-lifehub.app`, ARM64, 4 GB) som alltid är på, eftersom Macen
  kör ett jobb i taget: samma dag stod en webbdeploy i kö i 77 minuter. De lätta jobben utan inloggning går där. Allt som är tungt, kräver
  Java eller en webbläsare, eller deployar, stannar på Macen. Vilka jobb, växeln och driften: `docs/runners/pione.md`.
- **Ramverket (`cllp/ops-framework`) stannar på GitHubs maskiner.** Repot är publikt, och där kostar minuterna inget.

**Historik, samma dygn:**
- 23.24: alla jobb på Groks box, eftersom minuterna var slut.
- 05.59: alla Linux-jobb på `ubuntu-latest`, eftersom boxen fryses och dödade varje jobb den natten (fem gånger mellan 02.13 och 05.18).
- Sedan: den här regeln, när också kvoten för GitHubs maskiner visade sig slut.
