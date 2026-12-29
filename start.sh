#!/usr/bin/env bash
# Körs av startkroken i varje repo när en session startar (README.md, "Så läses reglerna"):
#
#   curl -fsSL https://raw.githubusercontent.com/cllp/wayofworking/main/start.sh | bash
#
# Lägger in reglerna på maskinen (installera.sh), och skriver ut samarbetet ordagrant plus en order att läsa de andra filerna.
# Det som skrivs ut hamnar i agentens sammanhang. Obs: Claude Code tar emot högst 10 000 tecken från en krok (dokumentationen för hooks,
# läst 2026-11-26), så bara samarbetet skrivs ut i sin helhet. Proven i prov.sh mäter att utskriften håller sig under taket.
#
# Hård regel: går något fel skrivs det ut som en order att stanna, aldrig tyst (arbetsregel 5). Kroken avslutar alltid med 0, så att texten når
# agenten: ett fel från en krok visas inte för agenten som en vanlig utskrift.
set -uo pipefail

KALLA="https://raw.githubusercontent.com/cllp/wayofworking/main"
FILER=(samarbete.md arbetsregler.md rita.md utveckling.md)

stanna() {
  cat <<EOF
STOPP. WAYOFWORKING: REGLERNA GICK INTE ATT LÄSA IN. STANNA.

$1

Börja inget arbete. Läs reglerna själv på https://github.com/cllp/wayofworking (samarbete.md, arbetsregler.md, rita.md och utveckling.md,
i den ordningen), och säg till CP i ditt första svar att startkroken föll och varför.
EOF
  exit 0
}

if [ -n "${WAYOFWORKING_DIR:-}" ]; then KAT="$WAYOFWORKING_DIR"
elif [ -d "$HOME/AI_Workfolder" ]; then KAT="$HOME/AI_Workfolder/wayofworking"
else KAT="$HOME/wayofworking"; fi
export WAYOFWORKING_DIR="$KAT"

# Kontrollen körs alltid ur det som just hämtats från main, aldrig ur en sparad kopia (cllp/lifehub.app#1487): molnmiljöns sparade
# installera.sh är från 2026-12-16 och mätte mot det gamla golvet 1000, så startkroken larmade på en hel rita.md i varje pass.
# Bara när hämtningen misslyckas (ingen väg ut) faller den tillbaka på kopian som redan ligger på maskinen.
if [ -z "${WAYOFWORKING_LOKAL:-}" ]; then
  if farsk="$(curl -fsSL -m 30 "$KALLA/installera.sh" 2>/dev/null)" && [ -n "$farsk" ]; then
    ut="$(printf '%s\n' "$farsk" | bash 2>&1)" || stanna "$ut"
  elif [ -f "$KAT/installera.sh" ]; then
    ut="$(bash "$KAT/installera.sh" 2>&1)" || stanna "$ut"
  else
    stanna "installera.sh gick inte att hämta från $KALLA, och det finns ingen kopia i $KAT."
  fi
fi
for f in "${FILER[@]}"; do [ -s "$KAT/$f" ] || stanna "$KAT/$f saknas efter hämtningen."; done

# LIFE HUB ÄR HEMMET FÖR REGLERNA OCH PROCESSEN I VÅRA EGNA REPON (CP 2026-12-29, cllp/lifehub.app#1863): "Oavsett var en agent väcks, om den ska
# jobba i Life Hub ska den läsa regler i Life Hub och processerna." lifehub.py säger 0 med texten, 3 när repot inte hör till Life Hub, och 1 med skälet
# när Life Hub inte svarade. Då skrivs skälet ut, och reglerna härifrån gäller tills det går igen.
if [ -f "$KAT/lifehub.py" ] && command -v python3 >/dev/null 2>&1; then
  LIVET="$(python3 -I "$KAT/lifehub.py" 2>/dev/null)"; KOD=$?
else
  LIVET="python3 eller $KAT/lifehub.py saknas på maskinen."; KOD=1
fi
if [ "$KOD" -eq 0 ]; then
  printf '%s\n' "$LIVET"
  cat <<EOF

────────────────────────────────────────────────────────────────────────
Processen ovan ersätter $KAT/utveckling.md. Ritar du något: läs $KAT/rita.md först. Repots egna regler står i dess CLAUDE.md och gäller efter Life Hub.

EOF
  cat "$KAT/samarbete.md"
  exit 0
fi
if [ "$KOD" -ne 3 ]; then
  cat <<EOF
LIFE HUB GICK INTE ATT LÄSA: ${LIVET:-okänt skäl}
Säg det till CP i ditt första svar. Reglerna nedan gäller tills det går, och inget arbete börjar utan ett ärende.

EOF
fi

cat <<EOF
WAYOFWORKING: REGLERNA FÖR ALLT ARBETE ÅT CP, I ALLA REPON. LÄS INNAN DU GÖR NÅGOT.

Källan är https://github.com/cllp/wayofworking ($(git -C "$KAT" rev-parse --short HEAD 2>/dev/null || echo okänd version)), på maskinen i $KAT.

1. Samarbetet står nedan, i sin helhet.
2. Läs med ditt läsverktyg, före första svaret, i den här ordningen:
   - $KAT/arbetsregler.md (arbetsreglerna)
   - $KAT/rita.md (hur vi ritar dokument och sidor)
   - $KAT/utveckling.md (fyra steg: kör, bygg, merga, tåget; gäller reponas där vi bygger kod)
3. Repots egna regler står i repots README.md, AGENTS.md och CLAUDE.md, under raden om wayofworking. De gäller efter dessa.

Har du inte läst filerna i punkt 2 har du inte läst reglerna. Säg det hellre än att gissa.

────────────────────────────────────────────────────────────────────────

EOF
cat "$KAT/samarbete.md"
exit 0
