# CI-processen, skissen

Processen i ord står i `utveckling.md`, avsnittet "SNABBT PÅ DAGEN, TÅGET PÅ NATTEN, DEPLOY SOM EGET STEG", och körarna i `korare.md`.
Den här mappen är samma process som bild, i profilen LifeHub (CP 2026-12-10: "Kan du göra en processskiss för hur hela CI processen?
LIFE HUB profilen.").

- **Specen är källan:** `ci-processen-v<version>.json`. Rendera med `npx --yes github:cllp/skissramverk <spec> <utkatalog>`, kräv
  `QA: inga fel`, och granska varje sid-PNG.
- **En ny version är en ny fil.** Ändras processen i `utveckling.md` ritas en ny version, och den gamla ligger kvar.
- **Läget på sida 2** (Fungerar, Byggd, Inte byggd) är en ögonblicksbild från versionens datum. Tonerna: salvia fungerar, ockra byggd
  men inte i drift, terrakotta inte byggd.

| Version | Datum | Vad |
|---|---|---|
| 1.0 | 2026-12-10 | Första versionen: flödet i fyra simbanor, vem gör vad, och läget efter det första skarpa tåget |
