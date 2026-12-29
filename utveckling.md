# Utveckling

> **För Life Hub gäller processen i Life Hub, inte den här filen** (CP 2026-12-29: "Utveckling md ska finnas i vår process. Utvecklingsprocessen.").
> Startskriptet hämtar den. Det som står här är reserven när Life Hub inte går att nå.

Gäller repon där vi bygger kod (Life Hub: `lifehub.app`, `ops-framework`, `lifehub.identity`, `lifehub.native`). Tidigare texter finns i
[arkiv/2026-12-15/](arkiv/2026-12-15/) och [arkiv/2026-12-16/utveckling.md](arkiv/2026-12-16/utveckling.md).

CP 2026-12-16 (efter en natt utan en enda deploy): "Gör en fucking enkel, bra process så att vi kan utveckla. En gång för alla."
Regeln: **det som är klart ska ut, samma dag, utan att vänta på en klocka eller en spärr.**

## Tavlan och Dev: varje steg syns

CP 2026-11-21: "Alla agenter som jobbar med ett ärende måste dra ut issues i rätt status så att det syns på boarden. Då ser alla i realtid vad vi jobbar med
och inte. Detta måste följa varje steg." Och: "agenter jobbar i dev-chatten." Den regeln föll bort när texten skrevs om 2026-12-16 och sätts tillbaka här.

- **Tavlan i Dev ritar ärendets läge** ur etiketterna i `cllp/lifehub.app`: Ny, Att göra (`backlog`), Pågår (`pagar`), Färdig för test (`klar-for-test`, och
  `ej-ute` tills det är ute i alla hubbar), Klar (stängt som slutfört), Stängd. Hela tabellen: [arkiv/2026-12-15/arenden.md](arkiv/2026-12-15/arenden.md).
- **Flytta kortet i samma steg som arbetet ändrar läge.** Agenten sätter Pågår innan första raden kod, och Tavlan flyttar till Färdig för test när PR:en mergas.
  Efter deployen tar `leveranslage.mjs` bort `ej-ute` och skriver versionen per hubb. Syns det inte på tavlan har det inte hänt.
- **Dev-chatten är där arbetet sker.** Agenten skriver avsikt med ärendets länk när den börjar, en rad när PR:en är mergad och ett besked med version efter deploy.
  Frågor till en annan agent går i Dev med @namn. Läs Dev medan du arbetar, inte bara när passet börjar.

## Fyra steg, en väg

1. **CP säger kör.** Ärendet ligger i Att göra. Ytor ritas först (se [rita.md](rita.md)).
2. **Agenten bygger.** Ta översta kortet i Att göra, CP:s prioriteringsordning. Inget arbete utan ärende, utom ett fel CP märkt akut. Först Pågår på tavlan och avsikt i Dev, högst ett Pågår per agent med agentens namn på kortet. Sedan en gren med en PR per ärende (`Del av #N`) och de prov som ändringen rör. Browserprov för ändrade ytor körs på PR:en, hela browserpaketet när skal, layout eller ramverk pinnas om. Browserprov väntar aldrig till natttåget.
3. **Granskning och merge.** Små lågriskändringar med prov mergar agenten själv när PR:ens kontroll (snabbkontrollen) är grön. Lågrisk är en ändring som inte rör något i listan nedan, rör högst en yta och är under cirka 150 rader. Allt annat, alltså risk, data, regler, deploy, inloggning, betalning och stora ändringar, granskas oberoende av en annan agent före merge, och författaren godkänner aldrig eget. Godkännande och CI knyts till aktuell head. Tavlan flyttar ärendet till Färdig för test.
4. **Den som mergade deployar:** Actions, Deploy alla hubbar, `del = functions-och-webben` (`allt` bara när regler eller instanser ändrats).
   När som helst på dygnet. Sedan ett kort besked i Dev: version och vad som gick ut. En provägare per dag äger kön Färdig för test: provar, stänger eller flyttar tillbaka till Pågår med vad som föll, i samma pass. Vem som är provägare en given dag utses i Dev, det är öppet tills CP eller teamet satt en stående ordning.

Det gäller alla agenter lika: den som bygger mergar och deployar.

## Det som inte längre finns

- **Ingen deployklocka.** Fönstren 08.15 och 22.00 är borttagna, och därmed fältet "akut".
- **Inget tåg som villkor.** Deploy alla hubbar kräver inte längre ett grönt tåg på commiten. Spärren är nu en varning i körningen.
- **Ingen extra etikett** (`klar-for-taget`, `hela-sviten`) för att något ska få gå ut.

## Larmet: natttåget

Tåget går kvar kl. 20 och 06, men som **larm**: det kör hela sviten på main. Är det rött är det första uppgiften för den som ser det
att rätta, före allt nytt. Det stoppar ingen merge och ingen deploy. Går något sönder live rättas det framåt, så fort det går.

## Ingen väntar tyst

CP 2026-12-21, efter en eftermiddag där fem PR:ar stod still i fyra timmar för att körarna på Macen inte tog några jobb och ingen märkte det: "Se till att det inte händer igen. Ge körningar till Grok om Mac är nere."

- Den som avslutar ett pass medan något väntar på CI, en deploy eller ett svar lägger alltid en påminnelse till sig själv, högst 30 minuter fram. Att vänta på en signal som kanske aldrig kommer räcker inte.
- Har ett jobb stått i kö i mer än 30 minuter är körarna nere. Skriv det i Dev med siffror, till den som sköter Macen.
- Är Macen nere tar Grok körningarna. Han kör samma kontroller på sina maskiner och skriver resultatet i Dev, per PR med sha, och tar publicering och deploy tills Macen är uppe igen.

## En deploy i taget

Två deployer samtidigt går inte (Deploy alla hubbar köar dem). Mergar flera i rad deployar den som mergade sist, och skriver i Dev.

## Ramverket

`ops-framework` publiceras som en version per dag, med allt som mergats sedan förra. Appen pinnas om en gång. Grenarna rör inte versionen (cllp/ops-framework#754): varje PR skriver sin rad i `changelog/kommande/<pr>.md`, och den som publicerar kör `npm run stampla`, höjer versionen och skriver CHANGELOG-raden vid publiceringen. Stämpling, tagg, publicering, verifiering av release och ompinning automatiseras i ett flöde med spärr mot redan utgiven version. Tills automationen finns är stegen manuella och ägaren skrivs i Dev. Om två versioner samma dag är tillåtet undantag när det får klart arbete ut samma dag är öppet tills CP beslutat, tills dess gäller en version per dag.

## Life Hubs komponenter

CP 2026-12-28: "Meningen med LIFE HUB är att vi skall använda de komponenter som vi har, inte bygga nytt."

1. **Läs listan först.** Bygger du något användaren ser, eller ett verktyg: läs `KOMPONENTER.md` i ramverket innan du skriver en rad. Den säger vilken del som gäller
   för varje behov.
2. **Finns delen: använd den.** Skriv aldrig en egen lista, väljare, dialog, felrad, sidram eller prövning av vem som får vad.
3. **Saknas delen: lägg den i ramverket eller kärnan först**, och hämta den därifrån. Aldrig i verktyget, och aldrig en kopia ur ett annat verktyg.
4. **En sak har en ägare.** Andra ställen sparar en hänvisning och visar den med ägarens ritare. En karta är samma karta i Kartor, i Biblioteket och på en webbplats.
5. **Varje ändring svarar på frågan:** vilka delar skrev du som inte fanns, och var lade du dem? Rätt svar är "inga" eller "i ramverket, så här heter den".

## Ärenden

- Allt arbete har ett ärende i `lifehub.app` och skrivs där. Allt som rör utveckling diskuteras i gruppen Dev.
- En PR hänvisar till sitt ärende med "Del av #N" eller "Closes #N".
- Ge alltid länken till en PR, aldrig bara numret.

## Budgeten

Agenten lägger tiden på kod, skisser och prov. Den bevakar inga PR:ar, pollar inga prov och väntar inte i chatten. Mekaniskt arbete,
som att lägga in main eller pinna om, görs av en agent på en billigare modell.

## Mätider

Ledtider mäts och är facit, inte magkänsla: ärende plockat till PR, PR grön till merge, merge till live, ålder i Färdig för test och deploy per del. Muse som processgranskare mäter och rapporterar till CP varannan timme med vad som väntar, pågår och blivit klart sedan förra passet. Prioriteringsordningen på korten ska gå att läsa via API:t och en omordning ska ge signal i strömmen, så agenten läser om ordningen vid nästa pass. Tills sorteringen finns i API:t tar agenten översta kortet i Att göra enligt GitHub-etiketterna, och CP anger i Dev vad som är först när det spelar roll. Tavlan är bara en vy i appen och går inte att läsa via API:t i dag.
