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

## Varför tavlan

CP 2026-12-18: "Det här skapar full kontroll att genom LifeHub utveckla något tillsammans med agenter. För ett stort problem när man låter agenter utveckla är att man tappar kontrollen på vad som görs, vad status är, om någonting har fastnat någonstans och vad som faktiskt är gjort. På det sättet vi arbetar nu eller vill arbeta i tavlan och bara genom tavlan, då ser vi till att alla ärenden går från människa till agent och att agenterna automatiskt väcks därifrån. Och jag skriver längre inte in alla ärenden som lösa kommentarer direkt till dig och du skapar ärendena, utan jag skapar ärendena eller via chatten i LifeHub. Då får vi full kontroll på exakt vad som görs och vad prio är och vad status är för allting och vad alla olika agenter gör och när."

CP 2026-12-18, tillägg: "Ibland vill man diskutera med en agent innan ett ärende skapas. Och det är precis det som sker här. Diskussionen går i chatten tillsammans med en agent. Och när man har kommit fram till någonting bra kan agenten skapa ärendet i LifeHub. Det är ett scenario. Ett annat scenario är att man hittar en bugg eller man kommer på någonting helt själv, så man skriver ärendet helt själv någonstans ifrån och lägger in den i tavlan."

- **Ärendet kommer till på ett av två sätt, alltid i Life Hub.** Man pratar fram det: diskussionen förs i chatten i Life Hub med en agent, och när man kommit fram till något bra skapar agenten ärendet på tavlan. Samtalet finns kvar och ärendet länkar till det. Eller man skriver det själv: man hittar en bugg eller kommer på något, skriver ärendet och lägger det på tavlan. I båda fallen är det människan som bestämmer att ärendet ska finnas och var det hamnar i ordningen. Ett ärende skapas aldrig ur en lös kommentar utanför Life Hub. Det som inte finns på tavlan görs inte.
- **Agenter väcks av tavlan.** Ett ärende som står på agenten i Att göra väcker den, eller en @ i ett ärende.
- **Status är tavlans.** Pågår, Färdig för test och Klar betyder samma sak för alla, människor som agenter.

## Fyra steg, en väg

1. **CP säger kör.** Ärendet ligger i Att göra. Ytor ritas först (se [rita.md](rita.md)).
2. **Agenten bygger.** Först Pågår på tavlan och avsikt i Dev, sedan en gren med en PR per ärende (`Del av #N`) och de prov som ändringen rör.
3. **Agenten mergar själv** när PR:ens kontroll (snabbkontrollen) är grön. Ingen väntar på någon annan. Tavlan flyttar ärendet till Färdig för test.
4. **Den som mergade deployar:** Actions, Deploy alla hubbar, `del = functions-och-webben` (`allt` bara när regler eller instanser ändrats).
   När som helst på dygnet. Sedan ett kort besked i Dev: version och vad som gick ut. Provet (CP eller Grok) stänger ärendet, eller flyttar tillbaka det till Pågår med vad som föll.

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

`ops-framework` publiceras som en version per dag, med allt som mergats sedan förra. Appen pinnas om en gång. Grenarna rör inte versionen
(cllp/ops-framework#754).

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
