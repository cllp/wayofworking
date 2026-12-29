#!/usr/bin/env python3
"""Hämtar reglerna, processen och det som väntar ur Life Hub och skriver ut dem för agenten. Körs av start.sh när ett samtal startar.

CP 2026-12-29: "Oavsett var en agent väcks, om den ska jobba i Life Hub ska den läsa regler i Life Hub och processerna."
Och: "Det ska inte bygga på ert eget minne."

Avslutar med 0 och text när det gick. Med 3 när repot inte hör till Life Hub. Med 1 och skälet på en rad när Life Hub inte svarade.
Nyckeln läses ur LIFEHUB_API_KEY. I en molnmiljö sätter proxyn den, och då räcker det som står här. Nyckeln skrivs aldrig ut.
Gruppen slås upp på namnet bland dem agenten är med i, så inget id står i det här repot.
"""
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request

BAS = os.environ.get("LIFEHUB_BAS", "https://my.life-hub.app/api/v1")
REPON = {"lifehub.app", "lifehub.identity", "lifehub.native", "lifehub.strategi", "ops-framework", "wayofworking"}
GRUPP = os.environ.get("LIFEHUB_GRUPP", "Dev")  # Gruppen där utvecklingen av Life Hub sker.
TAK = 8200  # Claude Code tar emot högst 10 000 tecken från en krok, och start.sh skriver samarbetet efteråt.


def repon(katalog):
    """Reponas namn där samtalet startar: katalogens eget, annars de som ligger direkt under den."""
    def ett(k):
        r = subprocess.run(["git", "-C", k, "remote", "get-url", "origin"], capture_output=True, text=True)
        return re.sub(r"\.git$", "", r.stdout.strip()).rsplit("/", 1)[-1] if r.returncode == 0 else ""
    eget = ett(katalog)
    if eget:
        return {eget}
    under = [os.path.join(katalog, d) for d in sorted(os.listdir(katalog))[:60]]
    return {n for n in (ett(d) for d in under if os.path.exists(os.path.join(d, ".git"))) if n}


def hamta(verb, kropp):
    nyckel = os.environ.get("LIFEHUB_API_KEY") or "satts-av-proxyn"
    fraga = urllib.request.Request(f"{BAS}/{verb}", data=json.dumps(kropp).encode(), method="POST",
                                   headers={"Authorization": f"Bearer {nyckel}", "Content-Type": "application/json"})
    with urllib.request.urlopen(fraga, timeout=25) as svar:
        return json.load(svar)


def texten(d):
    rader = ["LIFE HUB: HÄR BÖRJAR ALLT ARBETE. Hämtat nyss, och det gäller före det du minns.", "", "REGLER FÖR AGENTER"]
    rader += [f"{r['nr']}. {r['text']}" for r in d.get("regler") or []]
    rader += ["", "ORDNINGEN: " + d["galler"]] if d.get("galler") else []
    visade = set()
    for p in d.get("projekt") or []:
        steg = [s for s in p.get("steg") or [] if s.get("text")]
        if not p.get("namn"):
            continue
        rader += ["", f"PROJEKTET {p['namn']}: {p.get('beskrivning') or ''}".rstrip(),
                  "Stegen: " + ", ".join(s["namn"] + (" (ditt)" if s.get("ditt") else "") for s in p.get("steg") or [])]
        for s in steg:
            text = re.sub(r"\n{2,}", "\n", s["text"].strip())
            if (s["namn"], text) in visade:
                continue
            visade.add((s["namn"], text))
            rader += [f"[{s['namn']}] {text}"]
            rader += [f"Skill {k['namn']}: {k['text'].strip()}" for k in s.get("skills") or [] if k.get("text")]
    v = d.get("vantande") or {}
    def lista(namn, poster):
        return [namn + ": " + ", ".join(f"{x['arendeId']} ({(x.get('steg') or {}).get('namn', '')})" for x in poster)] if poster else []
    rader += ["", "VÄNTAR PÅ DIG"] + (lista("Att ta", v.get("steg")) + lista("Står still", v.get("stannade")) + lista("Tagna av dig, kanske i ett annat samtal", v.get("tagna")) or ["Inget just nu."])
    rader += [v["tagnaRegel"]] if v.get("tagna") and v.get("tagnaRegel") else []
    rader += ["", "SÅ ARBETAR DU",
              "1. Inget arbete utan ett ärende i Life Hub. Finns det inte: skapa det med projekt/arende. En människa flyttar det från Nytt.",
              "2. Ta steget med arbete/ta innan du börjar, och spara kvittot i samtalet. Säger svaret att någon annan har det: bygg inte.",
              "3. " + (d.get("varjeGang") or "Skriv en rad i ärendet i varje moment."),
              f"API: POST {BAS}/<verb> med nyckeln i Authorization: Bearer. Allt ovan i sin helhet: teamwork/vackunderlag. Hjälp: handbok/lista och handbok/hamta."]
    return "\n".join(rader)


def main():
    if not repon(os.getcwd()) & REPON and "--alltid" not in sys.argv:
        return 3
    try:
        grupper = hamta("grupper", {}).get("grupper") or []
        gruppen = next((g for g in grupper if g.get("namn") == GRUPP), None)
        if not gruppen:
            raise ValueError(f"agenten är inte med i gruppen {GRUPP}")
        d = hamta("teamwork/vackunderlag", {"groupId": gruppen["id"]})
        if not d.get("ok") or not d.get("regler"):
            raise ValueError(str(d.get("fel") or "svaret bar inga regler")[:200])
        ut = texten(d)
    except urllib.error.HTTPError as e:
        print("Nyckeln saknas eller gäller inte. Den finns i Mitt konto, Kopplingar, Mina agenter, och sätts som LIFEHUB_API_KEY." if e.code in (401, 403) else f"Life Hub svarade {e.code}.")
        return 1
    except Exception as e:  # noqa: BLE001  Skälet går till agenten, aldrig tyst (arbetsregel 5).
        print(f"{type(e).__name__}: {str(e)[:200]}")
        return 1
    print(ut if len(ut) <= TAK else ut[:TAK].rsplit("\n", 1)[0] + "\n[Avkortat. Läs resten med teamwork/vackunderlag innan du börjar.]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
