# Utveckling

Gäller repon där vi bygger kod (Life Hub: `lifehub.app`, `ops-framework`, `lifehub.identity`, `lifehub.native`). Tidigare texter finns i
[arkiv/2026-12-15/](arkiv/2026-12-15/) och [arkiv/2026-12-16/utveckling.md](arkiv/2026-12-16/utveckling.md).

CP 2026-12-16 (efter en natt utan en enda deploy): "Gör en fucking enkel, bra process så att vi kan utveckla. En gång för alla."
Regeln: **det som är klart ska ut, samma dag, utan att vänta på en klocka eller en spärr.**

## Fyra steg, en väg

1. **CP säger kör.** Ytor ritas först (se [rita.md](rita.md)).
2. **Agenten bygger** i en gren med en PR per ärende och kör de prov som ändringen rör.
3. **Agenten mergar själv** när PR:ens kontroll (snabbkontrollen) är grön. Ingen väntar på någon annan, ingen etikett behövs.
4. **Den som mergade deployar:** Actions, Deploy alla hubbar, `del = functions-och-webben` (`allt` bara när regler eller instanser ändrats).
   När som helst på dygnet. Sedan ett kort besked i Dev: version och vad som gick ut.

Det gäller alla agenter lika: den som bygger mergar och deployar.

## Det som inte längre finns

- **Ingen deployklocka.** Fönstren 08.15 och 22.00 är borttagna, och därmed fältet "akut".
- **Inget tåg som villkor.** Deploy alla hubbar kräver inte längre ett grönt tåg på commiten. Spärren är nu en varning i körningen.
- **Ingen extra etikett** (`klar-for-taget`, `hela-sviten`) för att något ska få gå ut.

## Larmet: natttåget

Tåget går kvar kl. 20 och 06, men som **larm**: det kör hela sviten på main. Är det rött är det första uppgiften för den som ser det
att rätta, före allt nytt. Det stoppar ingen merge och ingen deploy. Går något sönder live rättas det framåt, så fort det går.

## En deploy i taget

Två deployer samtidigt går inte (Deploy alla hubbar köar dem). Mergar flera i rad deployar den som mergade sist, och skriver i Dev.

## Ramverket

`ops-framework` publiceras som en version per dag, med allt som mergats sedan förra. Appen pinnas om en gång. Grenarna rör inte versionen
(cllp/ops-framework#754).

## Ärenden

- Allt arbete har ett ärende i `lifehub.app` och skrivs där. Allt som rör utveckling diskuteras i gruppen Dev.
- En PR hänvisar till sitt ärende med "Del av #N" eller "Closes #N".
- Ge alltid länken till en PR, aldrig bara numret.

## Budgeten

Agenten lägger tiden på kod, skisser och prov. Den bevakar inga PR:ar, pollar inga prov och väntar inte i chatten. Mekaniskt arbete,
som att lägga in main eller pinna om, görs av en agent på en billigare modell.
