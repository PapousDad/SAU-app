# SAU Voorbereiding — Blok 1

Trainingsschema app voor SAU/SRT selectievoorbereiding. Fighter Template + SE circuits.

## Bestanden

```
sau-app/
├── index.html       # De volledige app
├── manifest.json    # PWA manifest
├── sw.js            # Service worker (offline support)
├── vercel.json      # Vercel configuratie
└── icons/
    ├── icon-192.png
    └── icon-512.png
```

## Deployen op Vercel

### Stap 1 — GitHub
1. Ga naar [github.com](https://github.com) en log in
2. Klik op **New repository**
3. Naam: `sau-app` → klik **Create repository**
4. Upload alle bestanden via **uploading an existing file**
5. Sleep de volledige `sau-app` map erin → **Commit changes**

### Stap 2 — Vercel
1. Ga naar [vercel.com](https://vercel.com) en log in met GitHub
2. Klik **Add New → Project**
3. Selecteer je `sau-app` repository
4. **Framework Preset**: Other
5. **Root Directory**: laat leeg (of `.`)
6. Klik **Deploy**

Na deploy krijg je een URL zoals `sau-app.vercel.app`

### Stap 3 — Installeren op iPhone
1. Open de Vercel-URL in **Safari**
2. Tik op het **Deel-icoon** (vierkant met pijl omhoog)
3. Scroll naar beneden → **Zet op beginscherm**
4. Naam: "SAU Prep" → **Voeg toe**

De app werkt nu als een native app op je beginscherm, ook offline.

### Android
1. Open de URL in **Chrome**
2. Tik op de drie puntjes → **Toevoegen aan startscherm**

## Functies

- 9 weken trainingsschema (6 weken Fighter Template + 3 weken SE)
- Automatische gewichtsberekening per week
- Ploegendienst rooster (6-daags, start Nacht Op 4 mei)
- Training toewijzen per dag: Kracht / Krachtuithouding / HIC / Uithouding / Test
- Detailweergave lifts en SE circuit per dag
- Voortgangsbalk per week
- Donkere modus automatisch
- Offline beschikbaar na eerste bezoek
- Data opgeslagen in browser (localStorage)
