# Checklist de démonstration live + captures de secours

> Règle absolue : **ne jamais afficher `.env`, un jeton ou un secret**. Les commandes ci-dessous utilisent des variables locales et un compte de démonstration jetable.
> Règle Git : **jamais de push direct sur `main`** ; toute modification passe par une branche + PR, puis revert par PR.

## 0. À insérer dans le PPTX avant la soutenance

- **QR code CV** (slide 2) : remplacer le cadre « QR code CV — à insérer » par un QR code pointant vers un **lien public** du CV. Le lien `file:///C:/...` ne fonctionne pas sur le téléphone du jury.
- **Vidéos** (5 emplacements) : `videos/01-decouverte-app.mp4` (slide 3, 60–90 s), `videos/02-test-manuel.mp4` (slide 6, 20–30 s), `videos/03-tests-api.mp4` (slide 7, 20–30 s), `videos/04-playwright.mp4` (slide 8, 20–30 s), `videos/05-agents-telegram.mp4` (slide 15, ≤ 2 min). Dans PowerPoint : **Insertion > Vidéo > Ce périphérique**, puis déposer le fichier sur le cadre correspondant.
- **Profil** : compléter l’oral de la slide 2 par 2–3 phrases sur ton parcours (rien n’est pré-rempli sur la slide).

## 0 bis. État constaté lors de la préparation (30/12/2026)

| Élément | État |
|---|---|
| Dépôt `Football` | `main` = `6d55596`, propre ; tag `v3.1.1-campagne-finale` présent |
| Dépôt `football-qa-agents` | `main` = `cc22bf3`, propre |
| Stack principale Football | **démarrée pour les captures** : API `8001` healthy, UI `5174`, PostgreSQL `5433` |
| Stack de test isolée | **déjà démarrée** : API `8002` healthy, UI `5175`, PostgreSQL `5434` |
| Agents | gateway Telegram + bureau virtuel `127.0.0.1:5180` déjà lancés |
| Squash TM | **démarré pour les captures** : `http://localhost:8090/squash`, campagne CAMP-V3 chargée |
| CI GitHub Actions | dernier run **vert terminé** : #95 du 24/12/2026 (2 jobs, 3 min 17 s). Les runs du 30/12 étaient encore `queued` → vérifier leur statut avant la soutenance |
| Détecteur de changements | `last_sha` = `7e76882` ; `origin/main` = `6d55596` → `/changes` détecte **déjà** le revert #31 (4 fichiers, impact API + UI) |

> Les stacks principale et Squash ont été lancées pour produire les captures. Si tu préfères repartir de zéro : `docker compose down` dans `Football`, et `docker compose -f infra/squash/docker-compose.yml down` pour Squash (les volumes sont conservés).

---

## 1. À faire 15 à 30 minutes avant

### Services

```powershell
# Docker Desktop démarré, puis :
docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"

# Stack Football principale (si arrêtée) : 8001 / 5174 / 5433
cd C:\Users\MAbdo\Desktop\Football\Football
docker compose up -d --wait
curl.exe -s http://localhost:8001/health
curl.exe -s -o NUL -w "UI %{http_code}`n" http://localhost:5174/

# Stack de test isolée (si arrêtée) : 8002 / 5175 / 5434
cd C:\Users\MAbdo\Desktop\Football\football-qa-agents
docker compose -f infra/docker-compose.test.yml -p football-qa-test up --build -d --wait
curl.exe -s http://localhost:8002/health

# Bureau virtuel + gateway Telegram (si arrêtés)
.venv\Scripts\python.exe scripts\run_office.py
.venv\Scripts\python.exe -m app.telegram.gateway
curl.exe -s -o NUL -w "Bureau %{http_code}`n" http://127.0.0.1:5180/

# Squash TM (si arrêté) : compter 1 à 3 minutes avant réponse
cd C:\Users\MAbdo\Desktop\Football\Football
docker compose -f infra/squash/docker-compose.yml up -d
curl.exe -s -o NUL -w "Squash %{http_code}`n" http://localhost:8090/squash/login
```

- [ ] `8001/health` répond `{"status":"ok"}`
- [ ] UI `5174` répond 200
- [ ] stack test `8002/health` répond `{"status":"ok"}` et UI `5175` répond 200
- [ ] `5180` répond 200 dans le navigateur (bureau en lecture seule, SSE)
- [ ] Telegram : envoyer `/start` ou `/status` depuis le compte autorisé et vérifier la réponse du bot
- [ ] Squash : `8090/squash/login` répond 200 (connexion `admin` / `admin`, instance locale)

### Dépôts et références

```powershell
cd C:\Users\MAbdo\Desktop\Football\Football
git status --short          # doit être vide
git log -1 --oneline        # 6d55596
git tag --points-at HEAD    # vérifier la présence du tag attendu

cd C:\Users\MAbdo\Desktop\Football\football-qa-agents
git status --short          # doit être vide
git log -1 --oneline        # cc22bf3

# Lecture seule : vérifie ce que /changes va détecter
.venv\Scripts\python.exe scripts\detect_changes.py
```

- [ ] `Football` propre sur `main` `6d55596`
- [ ] `football-qa-agents` propre sur `main` `cc22bf3`
- [ ] `detect_changes.py` affiche le revert #31 (4 fichiers, impact API + UI) — **ne pas lancer `--record`** avant la démo
- [ ] CI : `gh run list --limit 5` — noter le dernier run vert et vérifier que les runs `queued` ont avancé

### Onglets et terminaux à préparer

- [ ] Onglet 1 : application `http://localhost:5174/` (se connecter avec un compte de démo ou prêt à le faire)
- [ ] Onglet 2 : `http://localhost:8001/docs` (Swagger, optionnel)
- [ ] Onglet 3 : GitHub → Actions → QA CI → dernier run vert (`https://github.com/MomoTeen07/football-qa/actions`)
- [ ] Onglet 4 : Squash `http://localhost:8090/squash/campaign-workspace` (puis cliquer sur `Football QA`)
- [ ] Onglet 5 : bureau virtuel `http://127.0.0.1:5180/`
- [ ] Terminal A : racine de `Football`, police agrandie, commandes de la slide 10 prêtes
- [ ] Terminal B (optionnel) : racine de `football-qa-agents` pour vérifier les services
- [ ] Téléphone ou Telegram Desktop ouvert sur le bot, prêt à taper `/changes`
- [ ] PowerPoint ouvert en mode présentateur (slide 1), chronomètre visible
- [ ] Dossier `soutenance\captures\` ouvert dans l'Explorateur (plan B à portée de clic)

### Vérifications rapides (facultatives mais recommandées)

```powershell
# 1 test Playwright ciblé (≈ 6 s) — vérifie que l'UI et la base répondent
cd C:\Users\MAbdo\Desktop\Football\Football\tests\playwright
npx playwright test tests/smoke.spec.js --reporter=line

# xfail ANO-001 (≈ 3 s) — vérifie que le test est bien en xfail
cd C:\Users\MAbdo\Desktop\Football\Football
$env:REAL_FOOTBALL_DATA='true'
.venv-qa\Scripts\python.exe -m pytest tests\pytest\tests\test_favorites.py `
  -k "unknown_team_cannot_be_added_as_favorite" -rx -q
```

- [ ] Playwright : `3 passed` (smoke) — ne pas lancer toute la suite si le temps est compté
- [ ] PyTest : `1 xfailed`, motif `ANO-001`
- [ ] Aucune fenêtre n'affiche de fichier `.env`, de token ou de mot de passe en clair

---

## 2. Déroulé live minuté (3 min 30, 14:00 → 17:30)

### Étape 1 — Test ciblé (≈ 45 s, slide 10)

```powershell
cd C:\Users\MAbdo\Desktop\Football\Football
$env:REAL_FOOTBALL_DATA='true'
.venv-qa\Scripts\python.exe -m pytest tests\pytest\tests\test_favorites.py `
  -k "unknown_team_cannot_be_added_as_favorite" -rx -q
```

- Attendu : `1 xfailed` avec le motif **ANO-001** (le test s'exécute, il n'est pas ignoré).
- Puis, si le temps le permet :

```powershell
cd tests\playwright
npx playwright test tests/smoke.spec.js tests/favorites.spec.js --reporter=line
```

- Attendu : tests verts sur l'interface réelle (accueil, prochains matchs, championnats, parcours favori).
- **Repli** : capture `05-pytest-xfail.txt` ou slide 17 (A1).

### Étape 2 — Anomalie ANO-001 rejouée (≈ 1 min 30, slide 10)

```powershell
$body = '{"email":"demo.ano001@example.com","password":"Password123!","name":"Demo"}'
$token = (Invoke-RestMethod -Method Post -Uri http://localhost:8001/api/auth/register `
  -ContentType 'application/json' -Body $body).access_token

$fav = @{ team_id = 987654321; league_code = 'PL'; team_name = 'Ghost FC' } | ConvertTo-Json
$r = Invoke-WebRequest -Method Post -Uri http://localhost:8001/api/favorites `
  -Headers @{ Authorization = "Bearer $token" } -ContentType 'application/json' -Body $fav
$r.StatusCode      # obtenu : 201  — attendu : 422
$r.Content
```

- Attendu : **`422 Unprocessable Entity`** (équipe inexistante dans le référentiel).
- Obtenu : **`201 Created`** avec `team_name = "Ghost FC"`.
- Ouvrir `http://localhost:5174/favorites` : la carte **Ghost FC** est présente ; cliquer dessus mène à une fiche inexistante.
- Si le compte `demo.ano001@example.com` existe déjà : utiliser un e-mail différent ou se connecter avec ce compte pour montrer l'interface ; l'appel API reste le même.
- **Repli** : slide 17 (A1), `captures/04-app-anomalie-ano001.png`, `04-reponse-api-ano001.txt`.
- **Nettoyage après la démo (facultatif)** : supprimer le favori Ghost FC depuis l'interface ou via `DELETE /api/favorites/{id}`.

### Étape 3 — CI, Allure, Squash (≈ 1 min, slide 10)

1. GitHub → Actions → QA CI : ouvrir le dernier **run vert** (#95 du 24/12/2026), montrer les 2 jobs et les 4 artefacts (`allure-report`, `playwright-report`, `postman-report`, `allure-results-backend`).
2. Ouvrir l'artefact **Allure** (ou le rapport local) : 131 résultats = 100 API + 4 xfail + 27 UI.
3. Squash : `http://localhost:8090/squash/campaign-workspace` → cliquer sur `Football QA` → statistiques : **54 SUCCESS / 5 FAILURE**, 59 exécutions, 91,5 %.

- **Repli** : slides 18–19 (A2/A3), captures `06`, `08`, `07`.
- **Attention** : si les runs du 30/12 sont encore `queued`, le dire simplement : le dernier run terminé est vert ; ne pas ouvrir un run en attente comme preuve de CI verte.

### Étape 4 — Pour aller plus loin : Football QA Agents (slide 15)

> **Format prévu : vidéo** `videos/05-agents-telegram.mp4` (≤ 2 min) avec le commentaire de la slide 15. Si tu veux le faire en live à la place, le déroulé ci-dessous reste valable. **Bon à savoir** : la référence enregistrée est `7e76882`. Le revert #31 (`6d55596`) est donc déjà vu comme un changement de 4 fichiers (impact API + UI). Tu peux démontrer le flux **sans créer de nouveau changement**, mais **une seule fois** : après `Synchroniser`, la référence avance à `6d55596`.

1. Sur Telegram : `/changes`
   - Attendu : message d'attente « Analyse des changements en cours… », puis aperçu avec commits, fichiers modifiés, extrait du diff lisible, diff OpenAPI, recommandation et plan, et les boutons **Synchroniser la stack de test** / **Ignorer pour l'instant** / **📄 Voir le diff complet**.
2. Appuyer sur **Synchroniser la stack de test**
   - Attendu : reconstruction Docker (peut prendre plusieurs minutes) ; message final « Stack de test synchronisée et démarrée … Référence enregistrée : SHA 6d55596… ».
   - Ne pas couper le bot pendant la reconstruction.
3. Taper `/testchange`
   - Attendu : mission ciblée API/UI sur les changements en attente ; messages de progression (étape, %, temps écoulé) ; **image live du bureau virtuel** remplacée toutes les 2,5 s ; rapport final (Markdown, JSON, Allure 2).
4. Ouvrir `http://127.0.0.1:5180/` : bureau virtuel en lecture seule, flux SSE, missions/rapports consultables.
5. Optionnel : `/testreport` pour afficher le dernier rapport.

- **Repli** : slides 19 (A3) et 20 (A4), captures `10-agents-bureau-live.png`, `11-agents-bureau-mission.png`, `12-agents-bureau-rapports.png`.
- **Sécurité** : ne jamais montrer le contenu de `.env` ; le bot n'affiche pas les secrets (rédaction).

---

## 3. Si `/changes` ne détecte plus rien (après une répétition ou après Synchroniser)

### Option A — répétition : restaurer l'état de référence (le plus simple)

`workspace/change_state.json` est **ignoré par Git** dans `football-qa-agents`. Avant une répétition :

```powershell
cd C:\Users\MAbdo\Desktop\Football\football-qa-agents
Copy-Item workspace\change_state.json workspace\change_state.backup.json
```

Après la répétition (sans avoir supprimé le backup) :

```powershell
Copy-Item workspace\change_state.backup.json workspace\change_state.json -Force
.venv\Scripts\python.exe scripts\detect_changes.py   # doit redétecter le revert #31
```

> Effet : `/changes` redétecte le même changement. La stack de test peut déjà avoir été reconstruite ; ce n'est pas grave, `Synchroniser` la reconstruira à l'identique. Ne pas committer le backup (fichier local ignoré, à supprimer après la soutenance).

### Option B — créer un petit changement temporaire puis le revert (procédure propre)

Le détecteur compare `origin/main` (après `git fetch`) à la dernière référence : **une simple modification non commitée n'est pas vue**. Il faut donc un commit sur une branche poussée, fusionné via **PR** (jamais de push direct sur `main`), puis un revert via PR.

**Créer le changement temporaire (avant la soutenance ou en répétition) :**

```powershell
cd C:\Users\MAbdo\Desktop\Football\Football
git switch main
git pull --ff-only
git switch -c chore/demo-soutenance

# Exemple : ajouter un commentaire temporaire dans frontend/src/pages/Home.jsx
# (ou un autre petit changement API/UI sans impact fonctionnel)
git add frontend/src/pages/Home.jsx
git commit -m "chore(demo): changement temporaire de soutenance"
git push -u origin chore/demo-soutenance
gh pr create --title "chore(demo): changement temporaire de soutenance" `
  --body "Démo de soutenance — à revert immédiatement après."
gh pr merge --merge --delete-branch

git switch main
git pull --ff-only
```

Puis dans Telegram : `/changes` → **Synchroniser** → `/testchange`.

**Revert après la démonstration :**

```powershell
cd C:\Users\MAbdo\Desktop\Football\Football
git switch main
git pull --ff-only
git switch -c chore/revert-demo-soutenance
git revert <SHA_DU_COMMIT_TEMPORAIRE>
git push -u origin chore/revert-demo-soutenance
gh pr create --title "chore(demo): revert changement temporaire de soutenance" --body "Revert de la démo."
gh pr merge --merge --delete-branch

git switch main
git pull --ff-only
git status --short          # doit être vide
```

- Ne jamais fusionner sans vérifier que la PR ne contient que le changement de démo.
- Après le revert, refaire `/changes` → Synchroniser si tu veux laisser la stack et la référence alignées sur `main`.
- Le merge d'une PR déclenche la CI ; si elle est en file d'attente, ce n'est pas bloquant pour la soutenance (le dernier run vert reste la référence).

---

## 4. Captures de secours (dossier `soutenance\captures\`)

| Fichier | Contenu | Remplace quelle étape |
|---|---|---|
| `01-app-accueil.png` | Accueil réel de l'application (prochains matchs, actualités) | démo UI / slide 3 ou 8 |
| `02-app-championnats.png` | Page championnats | démo UI / slide 8 |
| `03-app-favoris.png` | Tableau de bord `Mes favoris` sain (Real Madrid, Arsenal) | démo UI / slide 10 ou 17 |
| `04-app-anomalie-ano001.png` | `Mes favoris` avec la carte **Ghost FC** — preuve visuelle ANO-001 | étape 2 / slide 17 |
| `04-reponse-api-ano001.txt` | Requête POST + réponse HTTP 201 réelle (sans jeton) | étape 2 / slide 17 |
| `05-pytest-xfail.txt` | Sortie réelle du test xfail strict (motif ANO-001) | étape 1 / slide 17 |
| `06-github-actions-run-verte.png` | Run #95 vert, 2 jobs, 3 min 17 s, 4 artefacts | étape 3 / slide 9 ou 18 |
| `07-squash-campagne.png` | Squash TM : 54 SUCCESS / 5 FAILURE, 59 cas, 91,5 % | étape 3 / slide 10 ou 19 |
| `08-allure-rapport.png` | Allure : 131 résultats (100 API + 4 xfail + 27 UI) | étape 3 / slide 10 ou 18 |
| `10-agents-bureau-live.png` | Bureau virtuel 2D en direct (SSE, lecture seule) | étape 4 / slide 15 ou 19 |
| `11-agents-bureau-mission.png` | Bureau pendant une mission terminée (preview fourni) | étape 4 / slide 19 |
| `12-agents-bureau-rapports.png` | Vue rapports du bureau (preview fourni) | étape 4 / slide 19 |

> Les slides 17 à 20 du PPTX contiennent déjà ces captures, prêtes à afficher en plein écran.

---

## 5. Plan B par incident

| Incident | Réaction immédiate |
|---|---|
| Docker / API principale ne répond pas | Slide 17 (A1) + `04-reponse-api-ano001.txt` + `05-pytest-xfail.txt` ; expliquer le 422 attendu / 201 obtenu |
| Playwright ne démarre pas | Montrer `01-app-accueil.png` / `03-app-favoris.png` et le résultat pytest |
| GitHub inaccessible ou run en attente | Slide 18 (A2) + `06-github-actions-run-verte.png` ; préciser la date du run #95 |
| Allure non ouvert | Slide 18 (A2) + `08-allure-rapport.png` |
| Squash indisponible | Slide 19 (A3) + `07-squash-campagne.png` |
| Telegram ne répond pas | Slide 20 (A4) : dérouler le script `/changes` → Synchroniser → `/testchange` à l'oral, avec la capture bureau |
| `/changes` ne détecte rien | Ne pas improviser : montrer A4 et expliquer le mécanisme ; basculer sur la partie limites/recommandations |
| Synchronisation Docker trop longue | Laisser tourner, passer à la suite et revenir au message de fin ; ou montrer A4 |

**Règle d'or** : ne jamais laisser un écran d'erreur ou un terminal vide plus de 5 secondes. Basculer sur la slide de secours et continuer à parler.

---

## 6. Après la soutenance

- [ ] Revenir sur `main` propre dans les deux dépôts (`git status --short` vide)
- [ ] Si un changement temporaire a été créé : PR de revert fusionnée (pas de push direct sur `main`)
- [ ] Supprimer `workspace/change_state.backup.json` s'il a été créé
- [ ] Optionnel : supprimer le compte / favori de démonstration `Ghost FC` créé pour la démo
- [ ] Ne laisser aucun fichier `.tmp` ou capture de jeton dans le dossier de travail
- [ ] Vérifier que `.env` n'a jamais été affiché partagé ou commité (`git status` propre)
