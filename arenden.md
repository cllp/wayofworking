# Ärenden: från att något kommer in till att det är stängt

> Gäller de repon där vi bygger kod (kolumnen Utveckling i [repon.md](repon.md)). Den här filen samlar hela vägen på ett ställe: vilka lägen ett
> ärende och en inkorgspost kan ha, vem som sätter varje läge, vilka etiketter som finns och vem som gör vad fram till att ändringen är ute och
> provad. Reglerna bakom stegen, med sina händelser, står kvar där de står: [utveckling.md](utveckling.md), [arbetsregler.md](arbetsregler.md)
> (regel 9, 15, 19 och 20) och [samarbete.md](samarbete.md) (S3). Här står ordningen och vem som gör vad, och en hänvisning dit skälet står.

CP 2026-12-08 08.12: "Sedan vill jag veta hur det är tänkt att vi skall jobba med ärenden. Så alla statusar och processer är fullt utredda. Lägg
Fable på det så att det blir glasklart för alla."

Händelsen samma morgon: Inkorgen i gruppen Dev hade 91 poster. Många var gamla besked som "Datumomröstningen i chatten och kalendern (#379) är
ute: väntar på ditt test", och de stod på Ny fast ärendena stängdes i oktober (`cllp/lifehub.app` 1197). CP: "Vi kan inte ha det så. Nåt
funkar inte det blir brus." och "Jag avgör inte ett skit. Du äger backlog och vill att du fixar det." Mätt samma dag i de fyra kodrepona:
131 öppna ärenden, och ingen fil som beskrev hela vägen. Den stod utspridd i fyra dokument som säger olika saker om vem som mergar, vem som
deployar och vem som stänger (avsnittet sist).

Filen är skriven mot `main` plus arbetsregel 20 (wayofworking PR 7), där Lead Architect triagerar Ny.

## På en minut

- **Två saker har ett läge:** ärendet på GitHub och posten i appens Inkorg. De är inte samma sak. Ett ärende kan finnas utan post (skapat
  direkt på GitHub), och en post kan finnas utan ärende (ett kvitto, ett mejl, en idé).
- **Ärendets läge är en etikett:** ingen etikett är Ny, `backlog` är Att göra, `pagar` är Pågår, `klar-for-test` är Färdig för test och
  `parkerad` är Parkerad. Stängt som slutfört är Klar, stängt som inte planerat är Stängd. Exakt en lägesetikett åt gången.
- **Vems tur det är säger en annan etikett:** `vantar-claude`, `vantar-grok` eller `vantar-cp`. Lägesetiketten säger var arbetet står,
  köetiketten vem som ska göra nästa sak. Båda gäller, och de ersätter inte varandra.
- **Lead Architect (Claude) äger backloggen.** Inget står på Ny längre än till nästa genomgång (08.15 och 22.00).
- **Ett besked om läget skrivs i PR:en eller ärendet, aldrig som en ny post i Inkorgen.** Inkorgen är för det som kommer in, inte för
  kvittenser.
- **Grok provar, Claude stänger.** CP provar bara det som kräver hans telefon eller hans konto.

## ⛔ Besluten 8 dec

CP 2026-12-08 08.10: "Jag avgör inte ett skit. Du äger backlog och vill att du fixar det". Lead Architect tog därför de beslut utredningen
pekade ut som CP:s, och de gäller i hela filen:

| Fråga | Beslut |
|---|---|
| Vem stänger ett ärende i Färdig för test | Grok (QA) provar live och skriver utfallet i ärendet. Claude stänger med belägg. CP provar bara det som kräver hans telefon eller konto |
| Vad `vantar-cp` betyder | Bara att CP måste göra något: ett beslut bara han kan fatta (produktens riktning, pengar, hemligheter, hans egen data) eller ett prov som kräver hans telefon eller konto. Ett vanligt prov är `vantar-grok` |
| Vem tar bort `granskas` | Claude, vid genomgången |
| Vem prioriterar | Claude ([arbetsregler.md](arbetsregler.md), regel 20). CP kan ändra ordningen när han vill |
| Vem granskar Claudes egen kod | En oberoende agent och CI. Det Claude granskar åt andra agenter läser han rad för rad själv |
| CP:s gamla inkorgsposter | Avstämningen stänger poster med länk till ett stängt ärende eller en mergad PR (cllp/lifehub.app PR 1199). Ingen massändring för hand |
| Hur många ärenden står i Pågår | Ett per agent som arbetar, och agenten tar nästa först när det första är mergat eller lämnat vidare. Pågår betyder att någon arbetar på ärendet just nu. Det som väntar på en merge, ett prov eller ett beslut står i Färdig för test, Att göra eller hos den som ska svara, aldrig kvar i Pågår. CP 2026-12-08: "Och sen så jobbar vi med 1 ärende i taget." |
| Vad som händer med en idé utan beslut | Den stängs som inte planerad, med en rad i idélistan i cllp/lifehub.app (`docs/ideer.md`), så att inget glöms och backloggen bara bär det som ska göras. Parkerad är för det som är beslutat men väntar på något bestämt, och skälet står i ärendet. CP 2026-12-08: "vi gör färdigt alla issues eller stänger de issues som är där" |

## Ärendets lägen

```mermaid
stateDiagram-v2
    direction LR
    state "Ny" as Ny
    state "Att göra (backlog)" as AttGora
    state "Pågår (pagar)" as Pagar
    state "Färdig för test (klar-for-test)" as Test
    state "Parkerad (parkerad)" as Parkerad
    state "Klar (stängt som slutfört)" as Klar
    state "Stängd (stängt som inte planerat)" as Stangd

    [*] --> Ny: ärendet skapas
    Ny --> AttGora: Lead Architect triagerar
    Ny --> Parkerad: inte nu
    Ny --> Stangd: ska inte göras
    Ny --> Test: redan byggt och ute
    AttGora --> Pagar: en agent börjar eller en PR öppnas
    Pagar --> Pagar: en PR med Del av mergas
    Pagar --> Test: PR mergas
    Test --> Klar: provat och godkänt
    Test --> Pagar: provet föll
    AttGora --> Parkerad: inte nu
    Parkerad --> AttGora: tas upp igen
    Klar --> Ny: öppnas igen
    Stangd --> Ny: öppnas igen
```

| Läge | På GitHub | Vem sätter det, och när | Vad som händer sedan |
|---|---|---|---|
| **Ny** | Öppet, ingen lägesetikett | Ingen sätter det: ärendet är Ny när det skapas, av CP, en agent, appen (en post som blir ett ärende) eller kölarmet | Lead Architect ger det ett läge senast vid nästa genomgång: Att göra, Parkerad, Färdig för test om det redan är byggt, eller stängt med skälet i en kommentar (regel 20). Bär det `granskas` rör ingen det förrän etiketten är borta |
| **Att göra** | `backlog` | Lead Architect vid triagen. CP kan ändra ordningen. I appen: Flytta till Att göra | Den agent som har tur tar det översta, sätter Pågår och skriver avsikt i Dev med ärendets länk |
| **Pågår** | `pagar` | Agenten som börjar, innan första raden kod. Actionen Tavlan när en PR som nämner ärendet öppnas, och när en PR som skriver `Del av #N` mergas | Arbetet syns i en utkast-PR samma dag. När den sista PR:en mergas går ärendet till Färdig för test |
| **Färdig för test** | `klar-for-test`, och `ej-ute` tills ändringen är ute i alla hubbar | Actionen Tavlan när en PR som nämner ärendet mergas (utan `Del av`). Efter deployen tar `scripts/leveranslage.mjs` bort `ej-ute`, sätter `vantar-grok` (i dag `vantar-cp`, ändras i koden) och skriver versionen per hubb i en kommentar | Grok provar live. Går det: ärendet stängs som slutfört med en rad om vad som provades. Faller det: tillbaka till Pågår med `vantar-claude` och vad som föll, i samma steg |
| **Parkerad** | `parkerad`, ingen köetikett | Lead Architect eller CP, med en rad om varför. I appen: Parkera | Ingenting, och det är avsikten: ärendet ska kommas ihåg men väntar inte på någon. Tas det upp igen går det till Att göra |
| **Klar** | Stängt som slutfört (`completed`) | Claude, med Groks provutfall eller eget belägg i ärendet (regel 20). CP när provet krävde honom. I appen: Markera klar | Återkommer felet öppnas ärendet igen, och är då Ny |
| **Stängd** | Stängt som inte planerat (`not_planned`) | Lead Architect eller CP, med skälet i en kommentar. I appen: Markera stängd | Öppnas igen om skälet inte längre gäller |

Tre saker som inte är lägen men syns på kortet:

- **Väntar på deploy** är Färdig för test med `ej-ute`. Det går inte att prova än.
- **Redo att testa** är Färdig för test utan `ej-ute`. Varje hubb kör ändringen.
- **`granskas`** är en grind framför alla lägen: en kundrapport som ingen prövat ([utveckling.md](utveckling.md), avsnittet om `granskas`).

## Inkorgspostens lägen

En post är det som ligger i appens Inkorg: något en person skrev, ett mejl till en funktionsbrevlåda, ett förslag från TALK eller en rad från
en agent. Postens läge är fältet `status` (`functions/inkorgstatus.js` i `cllp/lifehub.app`). På skärmen heter lägena samma sak som ärendets.

```mermaid
stateDiagram-v2
    direction LR
    state "ny" as ny
    state "i-github (visas som Ny, I GitHub N)" as igithub
    state "Flyttad i appen" as flyttad {
        state "backlog (Att göra)" as backlog
        state "pagar (Pågår)" as pagar
        state "test (Färdig för test)" as test
        state "parkerad (Parkerad)" as parkerad
    }
    state "hanterad (Klar)" as hanterad
    state "avvisad (Stängd)" as avvisad

    [*] --> ny: posten skrivs
    ny --> igithub: sorten blir ett ärende och gruppen har ett repo
    ny --> flyttad: någon flyttar posten
    igithub --> flyttad: någon flyttar posten
    flyttad --> ny: Tillbaka till Ny, utan ärende
    flyttad --> igithub: Tillbaka till Ny, med ärende
    ny --> hanterad: Markera klar
    ny --> avvisad: Markera stängd eller Arkivera
    flyttad --> hanterad: Markera klar, eller ärendet stängs som slutfört
    flyttad --> avvisad: Markera stängd, eller ärendet stängs som inte planerat
    igithub --> hanterad: ärendet stängs som slutfört
    igithub --> avvisad: ärendet stängs som inte planerat eller raderas
    hanterad --> igithub: ärendet öppnas igen på GitHub
    avvisad --> igithub: ärendet öppnas igen på GitHub
    hanterad --> ny: Öppna igen, utan ärende
    avvisad --> ny: Öppna igen, eller ett svar med mejl
```

| Status | På skärmen | Vem eller vad sätter den | Vad som händer sedan |
|---|---|---|---|
| `ny` | Ny | Den som skriver posten: en person, en agent genom API:et, jobbet som hämtar mejl, TALK | Räknas i siffran på inkorgsikonen hos den den väntar på. Blir sorten ett ärende går den vidare till `i-github` av sig själv. Annars tar någon den: flyttar, markerar klar eller stänger |
| `i-github` | Ny, med raden I GitHub och numret | Servern (`inkorgTillArende`) när ärendet skapats på GitHub, eller knappen Skicka till GitHub. Också webhooken när ett stängt ärende öppnas igen | Posten följer ärendet. Den räknas inte i siffran: arbetet ligger på GitHub. Markera klar i appen stänger också ärendet. API:et säger nej och hänvisar till GitHub |
| `backlog` | Att göra | En person eller agent i appen eller genom API:et (planera) | Har posten ett ärende sätter servern etiketten `backlog` på det (`speglaPagarPaGithub`). Nästa steg är Pågår |
| `pagar` | Pågår | En person eller agent (starta) | Etiketten `pagar` sätts på ärendet. Nästa steg är Färdig för test eller Klar |
| `test` | Färdig för test | En person eller agent (testa) | Etiketten `klar-for-test` sätts på ärendet. Någon provar, och posten blir Klar eller går tillbaka |
| `parkerad` | Parkerad | En person eller agent (parkera) | Etiketten `parkerad` sätts på ärendet. Posten väntar inte på någon och räknas inte i siffran |
| `hanterad` | Klar | Markera klar på en post utan ärende. För en post med ärende: webhooken eller avstämningen när ärendet stängs som slutfört, eller Markera klar i appen, som stänger ärendet | Slutläge. Öppna igen ger Ny, eller `i-github` när ärendet öppnas igen på GitHub |
| `avvisad` | Stängd | Markera stängd eller Arkivera. För en post med ärende: ärendet stängdes som inte planerat, eller raderades | Slutläge. Ett svar med mejl på ett arkiverat mejlärende öppnar det igen på Ny |

## Hur postens läge och ärendets läge hänger ihop

Fem mekanismer, alla i `cllp/lifehub.app`. Den som undrar varför ett kort står där det står hittar svaret i en av dem.

| Riktning | Vad | Var | När |
|---|---|---|---|
| Post till ärende | En post i en sort som går till GitHub (Uppgift, Bugg, Förbättring, Övrigt) blir ett ärende i gruppens repo, med etiketterna `ops`, sorten och `prio:`. Posten får `i-github` och länken i `resultat.url` | `behandlaPost` i `functions/inkorgflode.js` | När posten skapas, eller med knappen Skicka till GitHub |
| Post till etikett | När postens status blir eller lämnar `backlog`, `pagar`, `test` eller `parkerad` sätts eller tas motsvarande etikett bort på ärendet | `speglaPagarPaGithub` i `functions/index.js`, `functions/pagaretikett.js` | Vid varje statusändring på posten |
| Ärende till post | När ärendet stängs eller öppnas igen får varje post med samma länk läget `hanterad`, `avvisad` eller `i-github` | Webhooken, `functions/github-webhook.js` och `satStatusForArende` | Inom sekunder, om leveransen kommer fram |
| Ärende till post, skyddsnätet | Länkade poster jämförs med ärendet på GitHub, och de som glidit rättas. Ett raderat ärende gör posten `avvisad` | Avstämningen, `avstamInkorgensStatus` och `avstamInkorgen` | Varje timme, högst 50 poster per körning |
| Ärende till tavlan | Ärendets etiketter och läge skrivs till gruppens ärendelista, som tavlan och fliken Ärenden ritar | Webhooken och den nattliga synken, `functions/arendelista.js` | Vid varje ändring på GitHub, och en gång per natt |

Det viktiga att veta, i dag:

- **En etikett som sätts på GitHub ändrar inte postens status.** Actionen Tavlan, `leveranslage.mjs` och en agent med `gh` skriver etiketten
  på ärendet. Webhooken för posten läser bara stängt och öppnat igen. Ett ärende utan post följer etiketterna fullt ut. Ett ärende som kom ur
  Inkorgen har en post, och tavlan i appen ritar det kortet ur postens status. Kortet kan alltså stå i Ny i appen medan ärendet står i
  Pågår på GitHub (avvikelse 2 nedan).
- **Avstämningen läser inte poster på Ny och inte länkar till andra repon än gruppens och appens.** En post som skrivs med en länk till ett
  ärende som redan är stängt får ingen webhook och ingen avstämning (`cllp/lifehub.app` 1197 rättar den första delen).
- **Ett mejl blir aldrig ett GitHub-ärende.** Det har sorten `mejl`, som stannar i appen, så att en kunds adress och text inte hamnar i ett
  repo.

## Etiketterna

### Läge: exakt en åt gången

`backlog`, `pagar`, `klar-for-test` och `parkerad`. Sätts och byts som tabellen över ärendets lägen säger. Byt, lägg inte till.

### Kö: vems tur det är

Regeln och händelsen står i arbetsregel 15. Exakt tre, och ingen fjärde.

| Etikett | Vems tur | Vem sätter | Vem tar bort |
|---|---|---|---|
| `vantar-claude` | Claude: bygga, granska, eller ett fel att titta på | Den som lämnar över till Claude: Grok efter en körning eller ett prov, CP efter ett beslut | Claude, i samma steg som nästa etikett sätts |
| `vantar-grok` | Grok: merge, körning, eller inloggning och konfiguration, med blocket i en egen kommentar | Claude. På en PR sätts den först när PR:en får mergas så fort CI är grön | Grok, i samma steg som kvittensen skrivs |
| `vantar-cp` | CP måste göra något: ett beslut bara han kan fatta (riktning, pengar, hemligheter, hans data) eller ett prov som kräver hans telefon eller konto (besluten 8 dec) | Claude, med frågan på en rad i ärendet och i Dev med ett omnämnande. Inte längre `leveranslage.mjs` efter en deploy: det som är ute väntar på Grok | CP:s svar tar inte bort den av sig självt: den som läser svaret byter etikett |

När en köetikett sätts ringer klockan: den som står på tur får en rad i Dev-gruppens chatt inom sekunder (`functions/koklocka.js`).
Parkerade och stängda ärenden har ingen köetikett.

### Markörer som en maskin sätter

| Etikett | Betyder | Sätts av | Tas bort av |
|---|---|---|---|
| `ej-ute` | Mergat men inte ute i alla hubbar. Kortet visar Väntar på deploy | Actionen Tavlan vid merge, när PR:en rör `web/`, `functions/` eller reglerna | `leveranslage.mjs`, sist i knappen Deploy alla hubbar, när varje hubb kör merge-commiten. Aldrig för hand |
| `granskas` | En kundrapport som ingen prövat. Ingen agent rör ärendet | Servern, på varje rapport ur menyn Rapportera fel eller önskemål, tillsammans med `kund` | Claude vid genomgången (besluten 8 dec). Aldrig agenten som ska bygga |
| `ko-larm` | Ett jobb har väntat mer än tio minuter på en körare | `scripts/kolarm.mjs`, som öppnar ett enda larmärende och stänger det när kön är borta | Skriptet. Larmärendet triageras inte och får inget läge |

### Sort, prioritet och ursprung: sätts av appen när en post blir ett ärende

| Etikett | Betyder |
|---|---|
| `ops` | Ärendet kom ur appens Inkorg. Bara ärenden med den syns på Idag |
| `arende`, `bugg`, `forbattring`, `ovrigt` | Postens sort (Uppgift, Bugg, Förbättring, Övrigt) |
| `prio:hog`, `prio:normal`, `prio:lag` | Postens prioritet (Bråttom, Normal, Kan vänta). Lead Architect sätter den också för hand vid triagen |
| `kund` | Rapporten kom från en kund, genom menyn |
| `ansvarig:gast` | Ärendet ligger hos en gäst utan konto |
| `due:ÅÅÅÅ-MM-DD` | Klart senast, speglat från posten |

### Övriga

`sessionstudio-stopp` (stoppar SessionStudio live eller App Store-bygget) sätts för hand av Lead Architect. `i-ko` hörde till statusvyn och
används inte. GitHubs egna förval (`bug`, `enhancement`, `question` och de andra) används inte: en bugg heter `bugg`.

## Från ärende till ute

Reglerna för varje steg står i [utveckling.md](utveckling.md) och arbetsreglerna. Här står ordningen.

| Steg | Vad som händer | Vem | Läge och etiketter efteråt |
|---|---|---|---|
| 1. In | Något blir ett ärende: CP skriver i Dev-inkorgen, en agent öppnar ett ärende, en kund rapporterar | Vem som helst | Ny |
| 2. Triage | Ärendet får ett läge, en prioritet och en rad om varför. Kräver det ett beslut av CP står frågan i ärendet, en gång, med rekommendationen först | Lead Architect (Claude), senast vid nästa genomgång | Att göra, Parkerad, eller stängt. `vantar-cp` bara om ett beslut saknas |
| 3. Börja | Läs Dev, skriv avsikt med ärendets länk, sätt Pågår, öppna grenen | Agenten som bygger | Pågår, `vantar-claude` |
| 4. Utkast-PR | Samma dag, ett arbetspass per PR och repo. PR:en skriver `Refs #N` när den gör hela ärendet och `Del av #N` när den gör en del. Aldrig `Closes` | Agenten som bygger | Tavlan håller ärendet i Pågår |
| 5. Prov och CI | Varje prov rött utan ändringen och grönt med den. CI grön | Agenten som bygger | Oförändrat |
| 6. Granskning | Den som skrev godkänner inte (regel 9). Claude granskar Groks och Codex kod. Vem som granskar Claudes egen kod står inte utskrivet (avvikelse 6) | Granskaren | `vantar-claude` medan granskningen väntar |
| 7. Klar att merga | Blocket till Grok i en egen kommentar, och `vantar-grok`. Etiketten är beskedet: den sätts bara när PR:en får mergas så fort CI är grön. Ska något gå först: MERGA EFTER och länken, och ingen etikett än | Claude | PR:en bär `vantar-grok` |
| 8. Merge | Grok mergar, skriver kvittensen i PR:en och tar bort etiketten. Blocket säger aldrig deploya (regel 19) | Grok | Tavlan flyttar ärendet till Färdig för test med `ej-ute`, eller håller det i Pågår om PR:en skrev `Del av` |
| 9. Deploy | Efter genomgången 08.15 och 22.00, allt på `main` i en omgång, med knappen Deploy alla hubbar. Utanför omgångarna bara ett fel som gör skada live nu, med skälet i körningen. Ingen väntar på deployen | Den som har omgången | Oförändrat tills varje hubb kör commiten |
| 10. Ute | Knappen mäter varje hubb, tar bort `ej-ute`, sätter `vantar-grok` och skriver versionen per hubb på ärendet. Kvittensen skrivs i varje mergad PR, och provlistan för omgången i Dev med ett omnämnande av CP | `leveranslage.mjs`, och den som har omgången | Färdig för test, redo att testa |
| 11. Prov | Någon provar live det ärendet säger ska provas | Grok (QA). CP bara när provet kräver hans telefon eller konto | Godkänt: steg 12. Faller: tillbaka till Pågår, `vantar-claude`, med vad som föll |
| 12. Stängt | Ärendet stängs som slutfört, med en rad om vad som provades och i vilken version | Claude, med provutfallet | Klar. Har ärendet en post blir den Klar av sig själv |

Rollerna i en rad var:

- **CP** är produktägare. Hans är produktens riktning och affärsbesluten, pengar och hemligheter, det som skriver i hans egen data, och
  vad klart betyder (S3). Han kan ändra ordningen i Att göra när han vill. Han triagerar inte.
- **Claude** är Lead Architect och utvecklingschef. Äger backloggen i alla repon (regel 20): triagerar Ny, håller lägena sanna, bygger,
  granskar andras kod och skriver beskeden.
- **Grok** mergar, och gör det som kräver inloggning eller konfiguration. Bygger efter en spec när Claudes budget inte räcker.
- **QA** provar det som står i Färdig för test och filar det som faller som nya ärenden eller som en kommentar med vad som föll.
- **Nya agenter** börjar i [README.md](README.md), läser Dev, tar det översta i Att göra som inte har en ägare, och skriver avsikt innan de
  börjar.

## Tre exempel

### En bugg från CP

1. CP skriver i Inkorgen i gruppen Dev: Nytt ärende, sorten Bugg, "Kalendern visar fel vecka". Posten är `ny`.
2. Servern skapar ärendet i `cllp/lifehub.app` med `ops`, `bugg` och `prio:normal`. Posten blir `i-github` och visar I GitHub och numret.
   Ärendet är Ny.
3. Vid nästa genomgång triagerar Claude: det är en bugg som syns för användaren, så det får `backlog` och `vantar-claude`, överst i Att göra,
   med en rad om varför.
4. Claude läser Dev, skriver avsikt med länken, sätter `pagar` och öppnar en utkast-PR med `Refs` och numret. Provet är rött utan ändringen
   och grönt med den.
5. CI är grön och granskningen klar. Claude skriver blocket och sätter `vantar-grok` på PR:en. Klockan ringer hos Grok.
6. Grok mergar och kvitterar i PR:en. Tavlan sätter `klar-for-test` och `ej-ute` på ärendet. Kortet visar Väntar på deploy.
7. Efter genomgången 22.00 går omgången ut. Knappen tar bort `ej-ute`, sätter `vantar-cp` och skriver versionen på ärendet. Provlistan i Dev
   nämner CP: "Öppna Kalender, vecka 50 ska börja måndag 7 december."
8. CP provar i telefonen. Det stämmer, och han stänger ärendet eller svarar ja så att Claude stänger det. Webhooken gör posten Klar. Stämmer
   det inte skriver han vad han såg, och ärendet går tillbaka till Pågår med `vantar-claude`.

Inget besked skrivs som en ny post i Inkorgen under vägen. Det CP ser är sin egen post, som byter läge.

### Ett förslag från en agent

1. Claude ser under ett annat arbete att sökningen läser hela samlingen (S9: berätta vad du såg på vägen) och öppnar ett ärende direkt på
   GitHub med vad som mättes. Ärendet är Ny och har ingen post i Inkorgen.
2. Det tas inte upp i samma pass bara för att det är nytt. Vid nästa genomgång triageras det mot resten av backloggen: beslutat men inte
   byggt går först (regel 20).
3. Utfallet är ett av tre. Att göra med en prioritet, om det ska byggas. Parkerad, om det är sant men inte nu, med en rad om när det tas upp.
   Stängt som inte planerat, om det inte ska göras, med skälet.
4. Kräver förslaget ett beslut som är CP:s, till exempel att det kostar pengar eller ändrar vad användaren ser, får ärendet läget Att göra,
   `vantar-cp`, och frågan en gång i ärendet och i Dev med ett omnämnande: frågan, rekommendationen och länken. Svarar han ja byts etiketten
   till `vantar-claude` och arbetet går vidare utan en fråga till.

### Ett mejl till funktionsbrevlådan

1. Någon mejlar gruppens adress. Jobbet hämtar brevlådan varje timme och skriver en post: `ny`, sorten Övrigt på mejlet, taggen mejl. Den
   ligger hos den som sorterar, och bara den personen får den i sin siffra. Är mottagningskvittot påslaget får avsändaren ärendets nummer.
2. Den som sorterar bekräftar agentens förslag, tar mejlet själv eller väljer sort och mottagare. Posten står kvar på `ny`, nu hos den som
   tog den.
3. Mottagaren sätter Pågår när arbetet börjar, och svarar kunden med Svara med mejl. Svaret sparas som en kommentar i tråden.
4. När saken är avklarad: Markera klar (`hanterad`). Ett mejl som inte ska hanteras, som ett nyhetsbrev: Arkivera (`avvisad`).
5. Svarar kunden på ett avslutat ärende öppnas det igen på Ny, med svaret i tråden.

Hela vägen stannar i appen. Mejlet blir aldrig ett GitHub-ärende, får inga etiketter och syns inte på utvecklingens tavla. Är mejlet en
felrapport om produkten skriver mottagaren ett eget ärende i Dev, utan kundens adress och text.

## Där verkligheten avviker i dag

Mätt 2026-12-08. Bevisen och rekommendationerna står i PR:en som lade in den här filen. Raderna står här för att den som följer filen inte
ska bli lurad av vad den ser, och de stryks när de är rättade.

1. **Besked har skrivits som poster i Inkorgen**, och de dubblerar Färdig för test, `vantar-cp` och kvittensen i PR:en. Det är bruset CP såg.
   [utveckling.md](utveckling.md) nämner fortfarande raden `att-merga` i Inkorgen på ett ställe och säger på tre andra att den är borta.
2. **Tavlan i appen och GitHub kan säga olika** om ett ärende som kom ur Inkorgen, eftersom en etikett satt på GitHub inte ändrar posten.
3. **Actionen Tavlan flyttar ett ärende på varje omnämnande och känner inte `parkerad`.** 13 parkerade ärenden fick `pagar` av en PR som
   bara räknade upp dem.
4. **Pågår betyder inte att någon arbetar.** 46 ärenden i `cllp/lifehub.app` står i Pågår, 37 av dem utan en öppen PR, och Att göra är tom.
5. **Färdig för test töms inte, och säger inte vems tur det är.** 43 ärenden, 27 av dem med `vantar-claude`. Ett prov som faller har hittills
   lämnat ärendet kvar där.
6. **Fyra dokument ger olika svar på vem som mergar, vem som deployar och vem som stänger.** Den här filen följer det senaste CP sagt
   (regel 15, 2026-12-02: Grok mergar). Vem som har deployomgången, vem som får stänga efter ett prov och vem som granskar Claudes egen kod är inte avgjort.
7. **`vantar-cp` har tre definitioner.** Här gäller regel 15: ett beslut eller ett prov i telefonen.
8. **Actionen Tavlan och `ej-ute` finns bara i `cllp/lifehub.app`.** I de andra repona sätts varje läge för hand.
