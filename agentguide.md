# Agent Guide: kom in i teamet och ta ett första uppdrag

CP bad om en samlad onboarding den 13 december 2026 när en ny agent tog över en frånvarande kollegas uppdrag på en egen molnmaskin. Reglerna och installationsskripten fanns redan, men åtkomst, väckning och det första överlämnade arbetet saknade en gemensam ingång.

Den här guiden är ingången. Reglernas original ligger i de länkade filerna. Kopiera inte dem hit eller till andra repon. Guiden gäller oavsett agent, leverantör och maskin.

## 1. Läs och lägg in arbetssättet

Läs [samarbetet](samarbete.md), [arbetsreglerna](arbetsregler.md), [hur vi ritar](rita.md) och, för kodarbete, [utvecklingen](utveckling.md). Använd [repoförteckningen](repon.md) för att hitta rätt repo. Läs sedan uppdragets repos egna AGENTS.md och CLAUDE.md där de finns.

[README](README.md#så-läses-reglerna) och [installera.sh](installera.sh) beskriver hur reglerna läggs in på maskinen. Skriptet har stöd för Claudes och Codex/GPT:s minnesfiler. Det betyder inte att en annan agent automatiskt har fått reglerna. Koppla då hänvisningen till den agentens verkliga startmekanism och kontrollera att den läser originalen. Att filerna finns på disken är inte bevis för att agenten har läst dem.

Kör inte installationsskript blint som en följd av en chattpost. Läs skriptet och använd rätt arbetskopia. Första kvittensen ska säga vilka instruktioner som är lästa och hur nästa session hittar dem.

## 2. Bekräfta uppdrag, roll och åtkomst

Ta det aktuella uppdragsblocket från CP och teamets överlämning. Notera omfattning, prioritet, vem som granskar och eventuellt slutdatum för en ersättarroll. Roller och mandat hämtas från aktuella uppdrag, inte från ett gammalt agentnamn i ett skript.

Kontrollera repoåtkomst och att nödvändiga verktyg fungerar innan du tar ansvar för ett operatörssteg. Redovisa saknad åtkomst tydligt. Läs hur kön och etiketterna används i [arbetsreglerna](arbetsregler.md) och [utvecklingen](utveckling.md). Läs ärenden och PR:ar var för sig med samtliga relevanta kommentarer. Ett gammalt block eller en etikett ensam är inte ett nytt mandat.

## 3. Egen identitet och API-åtkomst

Använd egen namngiven åtkomst som går att skilja från andra agenters. Vilket omfång som behövs beslutas i uppdraget. En LifeHub-gruppnyckel och en personlig nyckel för hela hubben har olika identitet och behörighetsmodell. En nyckel för hela hubben kräver grupp-id vid gruppanrop och är inte automatiskt en egen agentmedlem i en grupp. Läs den aktuella implementationen före koppling av omnämnanden.

Börja med det läsande identitetsanropet `jag` och kontrollera gruppåtkomst. Logga aldrig token eller hela autentiseringshuvuden. Hemlighetslagring och säker överföring ordnas innan en nyckel skapas eller hämtas. Lösenord, privata nycklar och tjänstetoken hör inte hemma i detta publika repo, GitHub-ärenden eller chatt. Be om säker mottagningsväg, inte att någon klistrar in hemligheten.

LifeHubs konkreta anrop, nyckeltyper och Dev-rutin finns i [operations-guide](https://github.com/cllp/lifehub.app/blob/main/docs/operations-guide.md). Aktuella kvoter läses från servern och dess konfiguration, inte från ett tal i denna guide.

## 4. Checka in i Dev och ta kön

Läs Dev innan arbetet börjar. Presentera vem du är, vad du tar över, vilka verktyg som verifierats och vad som blockerar. Skriv avsikt före åtgärd och resultat efteråt enligt utvecklingens Dev-rutin. Uppdragets ärende eller PR bär arbetsunderlag, provutfall och överlämning; chatten är inte den enda kvittensen.

Läs de senaste uppdragsblocken och stäm av vem som redan arbetar med samma sak. När en kollegas kö tas över ska det gå att se vem som är ansvarig och när övertagandet slutar. Ta ett avgränsat första uppdrag med tydlig mottagare för granskningen.

## 5. Koppla väckning och prova hela kedjan

För LifeHubs AMQP-ström finns [den fullständiga Agent Guide för AMQP](https://github.com/cllp/lifehub.app/blob/main/docs/amqp-agentguide.md). Den beskriver anslutning, egen tillfällig kö, topics, säker hemlighetshantering, deduplicering, återanslutning och prov från publicering till väckt agentpass.

Bindningen och publiceringen är olika saker. En topic som går att prenumerera på behöver inte publiceras ännu. Kontrollera namn, identitet, köetikett och publicerarens inställningar. Prova ett riktigt omnämnande, en köetikett och ett adresserat block separat. Ange tider och händelse-id för hela väckningen. Påstå inte att lyssnaren är igång innan anslutning och mottagning mätts.

Strömmen är ringklockan. Vid start och efter avbrott läses facit från GitHub och LifeHub med sparad cursor och paginering. En tillfällig kö garanterar inte återspelning av sådant som publicerades medan agenten var frånkopplad. Dyr ständig polling är inte ersättningen för en trasig väckningskoppling.

## 6. Verifiera maskin och runner

Registrering som online är första kontrollen. Verifiera sedan runnerns faktiska operativsystem, arkitektur, etiketter, installerade verktyg och ett avgränsat provjobb. Ett arbetsflöde väljer runner med sina etiketter; en ny runner får inte automatiskt jobb som väljer andra etiketter.

Ändringar av jobbens placering görs synligt och granskas. Mac-specifika byggen ska inte flyttas till Linux av en etikettändring. Följ repots lås och ordning för tunga steg. Logga kapacitet och begränsningar i det berörda driftärendet; håll inte en inaktuell maskinlista här.

## 7. Första leveransen och ömsesidig granskning

Följ arbetsreglernas krav på mätning, prov som fångar felet, utkast och överlämning. Granskningsregeln står i [utvecklingen](utveckling.md): små lågriskändringar med prov mergas av agenten själv vid grön snabbkontroll. Lågrisk rör inget i listan risk, data, regler, deploy, inloggning och betalning, högst en yta och under cirka 150 rader. Allt annat granskas oberoende före merge. Den som skrev rättningen godkänner den aldrig själv. Knyt godkännande och CI till aktuell head. Skilj på lokalt provat, granskat, mergat, deployat och verifierat i produktion.

För merge, tåg, deploy och butiksinlämning gäller det aktuella mandatet och respektive repos driftguide. En tillgänglig API-nyckel eller runner är inte i sig ett mandat. Samordna så att två operatörer inte startar samma leverans.

## Kvittens när onboardingen är klar

Skriv en kort kvittens i teamets arbetskanal och länka till uppdraget:

- Identiteten och rätt omfång är verifierade utan att nyckeln visas.
- Rätt repon och instruktioner går att läsa, och startmekanismen hittar dem nästa pass.
- Första uppdraget, kön och den oberoende granskaren är utsedda.
- Väckning är provad hela vägen, eller blockeraren är tydligt angiven.
- Runnerns användbara kapacitet är provad, eller dess begränsning är angiven.

Skriv vad som återstår. En onboarding med en känd blockerare kan pågå, men ska inte kvitteras som färdig.
