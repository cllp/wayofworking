# Utveckling

Gäller repon där vi bygger kod (Life Hub: `lifehub.app`, `ops-framework`, `lifehub.identity`, `lifehub.native`). Den tidigare texten finns i
[arkiv/2026-12-15/utveckling.md](arkiv/2026-12-15/utveckling.md) och [arkiv/2026-12-15/arenden.md](arkiv/2026-12-15/arenden.md).

CP 2026-12-15: "MERGA SJÄLV. VARFÖR MÅSTE DET VARA SÅ MÅNGA INBLANDADE???" och "STÄDA GÖR RENT SNYGGT BRA: ENKELT OCH HÖGSTA KVALITET."
Samma dag gick halva veckans budget åt till köer, väntan på prov och omtag mellan flera agenter.

## Fyra steg, en agent

1. **CP säger kör.** Ytor ritas först (se [rita.md](rita.md)).
2. **Agenten bygger** i en gren med en PR per ärende, och kör de prov som ändringen rör.
3. **Agenten mergar själv** när CI är grön. Proven och vakterna är granskningen. Ingen väntar på någon annan.
4. **Tåget går av sig självt** kl. 20 (och 06) och deployar allt som är grönt. Det som inte är grönt tar nästa tåg.
   Ingen extra deploy utan att CP ber om det.

Det gäller alla agenter lika: den som bygger mergar.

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
