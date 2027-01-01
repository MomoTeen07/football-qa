# Soutenance Football QA — dossier de préparation

Support et conduite de soutenance pour le projet final **Football QA** (formation Testeur QA 2026 — BStorm), présenté par **Abdoulkarim Mohamed**.
Dossier créé hors des deux dépôts Git : aucun code applicatif ni fichier de configuration n'a été modifié.

## Fichiers livrés

| Fichier | Usage |
|---|---|
| `Soutenance_Football_QA.pptx` | Support principal 16:9, **20 slides** : 16 slides de présentation (0:00 → 25:00) + 4 slides de secours A1–A4. Les **notes du présentateur** contiennent le script oral et le timing. |
| `Soutenance_Football_QA.pdf` | Export PDF du PPTX (projection de secours / impression). |
| `script_oral.md` | Script oral **slide par slide avec timing** (25 min) et consignes de démonstration. |
| `checklist_demo_live.md` | Checklist de préparation, déroulé live, procédure `/changes → Synchroniser → /testchange`, plan B, nettoyage. |
| `questions_jury.md` | ~45 questions probables du jury avec réponses prêtes (ISTQB, technique, anomalies, chiffres, CI, Football QA Agents, pièges). |
| `captures/` | Captures de secours réelles + sorties texte (voir tableau ci-dessous). |
| `outils/generer_soutenance.py` | Générateur reproductible du PPTX (archive ; nécessite `python-pptx` dans un dossier temporaire, non installé dans les dépôts). |

## Structure du PPTX (version 2)

| # | Slide | Timing |
|---:|---|---|
| 1 | Titre — Abdoulkarim Mohamed | 0:00–0:30 |
| 2 | Qui suis-je + **QR code CV** | 0:30–1:15 |
| 3 | Découvrir Football QA — **vidéo** | 1:15–3:00 |
| 4 | Périmètre : ce que je teste / ne teste pas | 3:00–5:00 |
| 5 | Risques : criticité = probabilité × impact | 5:00–6:30 |
| 6 | Test manuel — **vidéo à gauche / résultats à droite** | 6:30–8:30 |
| 7 | Tests API — **vidéo à gauche / résultats à droite** | 8:30–10:30 |
| 8 | Automatisation UI — **vidéo à gauche / résultats à droite** | 10:30–12:30 |
| 9 | Intégration continue GitHub Actions | 12:30–14:00 |
| 10 | **Démo live** : test + ANO-001 + pipeline | 14:00–17:30 |
| 11 | Bilan de campagne | 17:30–18:45 |
| 12 | Anomalies | 18:45–20:00 |
| 13 | Limites & risques résiduels | 20:00–21:00 |
| 14 | Recommandations & prise de recul | 21:00–22:00 |
| 15 | **Pour aller plus loin** — Football QA Agents (vidéo) | 22:00–24:00 |
| 16 | Conclusion & questions | 24:00–25:00 |
| 17–20 | Secours A1–A4 (captures : app/ANO-001, CI/Allure, Squash/bureau, flux Telegram) | sauvegarde |

### À insérer dans le PPTX avant la soutenance

1. **QR code CV** (slide 2) : le cadre est un emplacement réservé. Il faut un **lien public** vers le CV (Google Drive, OneDrive, GitHub Pages…). Le lien fourni `file:///C:/Users/MAbdo/Desktop/Abdoulkarim_Mohamed_TesterDeveloper_CV.pdf` ne fonctionne **pas** sur un téléphone : un QR code pointant vers un fichier local ne se scanne pas depuis un autre appareil.
2. **Vidéos** (5 emplacements avec bouton play et nom de fichier attendu) :
   - `videos/01-decouverte-app.mp4` (slide 3, 60–90 s)
   - `videos/02-test-manuel.mp4` (slide 6, 20–30 s)
   - `videos/03-tests-api.mp4` (slide 7, 20–30 s)
   - `videos/04-playwright.mp4` (slide 8, 20–30 s)
   - `videos/05-agents-telegram.mp4` (slide 15, ≤ 2 min)

   Dans PowerPoint : **Insertion > Vidéo > Ce périphérique**, puis déposer le fichier sur le cadre. Les captures de secours restent dans les slides A1–A4.
3. **Profil** (slide 2) : compléter l'oral en 2–3 phrases (parcours, stage, appétit pour le test) — la slide ne contient plus de texte « à compléter ».

## Chiffres et périmètre (état vérifié le 30/12/2026)

### Livrable `MomoTeen07/football-qa` — `main` = `6d55596`, tag `v3.1.1-campagne-finale`

- **59 cas manuels** (36 V1 + 14 V2 + 9 V3), **54 conformes (91,5 %)**, **5 anomalies** (0 bloquante, 2 majeures, 3 moyennes).
- **226 vérifications** : 222 passantes + 4 `xfail(strict=True)` = 19 backend + 100 API (+4 xfail) + 27 UI + 76 assertions Postman (31 requêtes).
- **25/25 exigences**, **18/18 endpoints**, **6/6 risques ≥ 6**, **1/1 parcours critique UI**.
- **Squash TM 15.0.3** : 25 exigences, 59 cas, 59 exécutions, **54 `SUCCESS` / 5 `FAILURE`**.
- **Allure agrégé** (artefact du dernier run vert #95) : **131 résultats** = 100 API passants + 4 xfail + 27 UI Chromium.
- **Playwright** : **27 tests UI** en **6 suites**, 7 Page Objects, Chromium uniquement.
- **CI GitHub Actions** : 2 jobs, dernier run **terminé vert** = **#95 du 24/12/2026** (3 min 17 s, 4 artefacts). Les runs du 30/12 étaient encore `queued` au moment de la préparation.

### Pour aller plus loin : `MomoTeen07/football-qa-agents` — `main` = `cc22bf3`

- 8 agents (1 manager + 7 spécialistes), **242 tests pytest** et **`ruff check` OK** (vérifiés).
- Telegram : `/changes` → **Synchroniser** → `/testchange`, diff lisible, progression, Gemini désactivé (déterministe), **à la demande** (aucun scheduler).
- Bureau virtuel local `http://127.0.0.1:5180` en lecture seule (SSE) ; **image live Telegram toutes les 2,5 s** pendant les commandes `/test…`.
- Stack de test isolée : `8002 / 5175 / 5434` (`MOCK_FOOTBALL_API=true`).

### Précisions / corrections par rapport au brief initial

1. **« Allure : 59 résultats » et « Playwright : 11 scénarios UI »** ne concernent pas la campagne Football : ce sont les résultats de la **mission de référence de Football QA Agents** (`7e30889c18cd` : 21 sondes + 27 tests API + 11 scénarios UI = 59 résultats Allure). Pour Football, les chiffres vérifiés sont **Allure 131 résultats** et **Playwright 27 tests UI**.
2. **CI** : le dernier run vert terminé est le #95 du 24/12/2026. Les runs des 30/12 (dont le revert #31) étaient en file d'attente GitHub Actions. Vérifier leur statut avant la soutenance (`gh run list --limit 5`).
3. **Tag** : le tag `v3.1.1-campagne-finale` existe dans le dépôt ; la référence annoncée est `main` = `6d55596`.
4. **Démo `/testchange`** : la référence enregistrée par le détecteur de changements est `7e76882`, et `origin/main` est `6d55596`. Le **revert #31** (4 fichiers, impact API + UI) est donc **déjà détecté** par `/changes` : la démo est prête sans nouveau commit, mais utilisable **une seule fois** (après Synchroniser, la référence avance). Pour refaire la démo : restaurer `workspace/change_state.json` (sauvegarde locale) ou créer un changement temporaire par branche + PR puis le revert par PR (procédure dans `checklist_demo_live.md`).

## Captures de secours (`captures/`)

| Fichier | Source / preuve |
|---|---|
| `01-app-accueil.png`, `02-app-championnats.png` | Application locale réelle (`localhost:5174`, stack principale) |
| `03-app-favoris.png` | Tableau de bord `Mes favoris` sain (compte de démonstration) |
| `04-app-anomalie-ano001.png` | Carte **Ghost FC** affichée après POST réel — preuve visuelle ANO-001 |
| `04-reponse-api-ano001.txt` | Réponse HTTP 201 réelle (sans jeton) |
| `05-pytest-xfail.txt` | Sortie réelle du test `xfail` strict (motif ANO-001) |
| `06-github-actions-run-verte.png` | Page GitHub Actions du run #95 vert |
| `07-squash-campagne.png` | Squash TM local, campagne CAMP-V3 (54/5, 91,5 %) |
| `08-allure-rapport.png` | Artefact Allure du run #95 (131 résultats) |
| `10-agents-bureau-live.png` | Bureau virtuel local en direct (`127.0.0.1:5180`) |
| `11-agents-bureau-mission.png`, `12-agents-bureau-rapports.png` | Previews fournies par le dépôt `football-qa-agents` |

## État des services après préparation

Les services suivants ont été démarrés pour produire les captures et **restent lancés** (à arrêter si besoin) :
- Stack Football principale : API `8001`, UI `5174`, PostgreSQL `5433` ;
- Squash TM : `http://localhost:8090/squash` (campagne CAMP-V3 chargée) ;
- Étaient déjà lancés : stack de test isolée `8002 / 5175 / 5434`, gateway Telegram, bureau virtuel `5180`.

Aucun secret n'a été affiché, journalisé ou enregistré dans ce dossier ; les scripts temporaires contenant un jeton ont été supprimés.

## Régénérer le support (optionnel)

```powershell
python -m pip install --target "$env:TEMP\pptx-lib" python-pptx
$env:PYTHONPATH = "$env:TEMP\pptx-lib"
python soutenance\outils\generer_soutenance.py
```

Le générateur lit uniquement les images de `soutenance/captures/` et n'accède ni à `.env` ni aux dépôts.
