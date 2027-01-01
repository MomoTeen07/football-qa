# Script oral — Soutenance Football QA (version 2)

**Format : 25 minutes de présentation + 5 à 10 minutes de questions**
Public : jury mixte BStorm (technique / pédagogique) · Support : `Soutenance_Football_QA.pptx` (slides 1 à 16 + secours A1–A4, slides 17 à 20)

> **À insérer avant la soutenance**
> - **QR code CV** : remplacer le cadre « QR code CV — à insérer » (slide 2 et rappel possible slide 16) par un QR code pointant vers un **lien public** (Google Drive, OneDrive, GitHub Pages…). Un lien `file:///...` ne fonctionne pas sur le téléphone du jury.
> - **Vidéos** : 5 emplacements sont prévus (slide 3 découverte app, slide 6 test manuel, slide 7 tests API, slide 8 Playwright, slide 15 agents). Dans PowerPoint : cliquer sur le cadre de l’emplacement ou faire **Insertion > Vidéo > Ce périphérique** et déposer le fichier. Conserver les captures de secours (slides 17–20).
> - Le texte « Profil à l'oral » n'est plus sur la slide : complète simplement l'introduction orale (2–3 phrases).

| # | Slide | Timing | Durée |
|---:|---|---|---:|
| 1 | Titre | 0:00–0:30 | 30 s |
| 2 | Qui suis-je + QR code CV | 0:30–1:15 | 45 s |
| 3 | Découvrir Football QA (vidéo) | 1:15–3:00 | 1 min 45 |
| 4 | Périmètre : ce que je teste / ne teste pas | 3:00–5:00 | 2 min |
| 5 | Risques : criticité = probabilité × impact | 5:00–6:30 | 1 min 30 |
| 6 | Test manuel — vidéo à gauche / résultats à droite | 6:30–8:30 | 2 min |
| 7 | Tests API — vidéo à gauche / résultats à droite | 8:30–10:30 | 2 min |
| 8 | Automatisation UI — vidéo à gauche / résultats à droite | 10:30–12:30 | 2 min |
| 9 | Intégration continue GitHub Actions | 12:30–14:00 | 1 min 30 |
| 10 | **Démo live** : test + ANO-001 + pipeline | 14:00–17:30 | 3 min 30 live |
| 11 | Bilan de la campagne | 17:30–18:45 | 1 min 15 |
| 12 | Anomalies | 18:45–20:00 | 1 min 15 |
| 13 | Limites & risques résiduels | 20:00–21:00 | 1 min |
| 14 | Recommandations & prise de recul | 21:00–22:00 | 1 min |
| 15 | **Pour aller plus loin** — Football QA Agents | 22:00–24:00 | 2 min |
| 16 | Conclusion & questions | 24:00–25:00 | 1 min |
| — | Questions du jury | 25:00–35:00 | 5 à 10 min |

---

## Slide 1 — Titre (0:00–0:30)

> Bonjour, je m'appelle **Abdoulkarim Mohamed**, bachelier en informatique de gestion. Je présente mon projet final de la formation Testeur QA 2026 : **Football QA**, une campagne de test complète sur une application web réelle. Le livrable est le dépôt `MomoTeen07/football-qa`, sur `main` au commit `6d55596`, avec le tag `v3.1.1-campagne-finale`.
>
> En une phrase : **59 cas manuels, 226 vérifications dont 222 passantes et 4 xfail, 5 anomalies documentées, 25 exigences sur 25 tracées**.

## Slide 2 — Qui suis-je + QR code CV (0:30–1:15)

> Je m'appelle Abdoulkarim Mohamed, bachelier en informatique de gestion, et je suis la formation Testeur QA 2026 chez BStorm. Je m'intéresse à la **qualité logicielle**, à l'**automatisation des tests** et aux dispositifs de vérification reproductibles. Ce projet final m'a permis de dérouler toute la chaîne QA sur une application web réelle. Vous avez sur la droite un **QR code vers mon CV**.
>
> *(Personnalise ici en 2–3 phrases : parcours, stage éventuel, ce qui t'a amené au test logiciel.)*

Transition : « Je passe tout de suite à l'application. »

## Slide 3 — Découvrir Football QA (1:15–3:00)

**Vidéo à lancer (60–90 s) :** `videos/01-decouverte-app.mp4` (parcours visiteur puis authentifié).

> Voici **Football QA**, l'application que j'ai choisie comme système sous test : **React/Vite** côté interface, **FastAPI** en Python 3.12, **PostgreSQL 16**, **JWT** et **Docker Compose**, avec **18 endpoints REST**.
>
> Elle couvre les championnats, classements, calendrier, buteurs et passeurs, actualités et presse, la fiche équipe enrichie, le détail de match avec confrontations et le tableau de bord des favoris. **J'ai soumis ce choix au formateur, qui l'a validé avant le début des travaux.**
>
> L'application n'a **volontairement pas été corrigée** : les anomalies que je vais montrer sont la preuve de la démarche QA. V2 et V3 ont été exécutées sur des données réelles ; V1 en mode simulé, avec un budget de 0 €.

Transition : « Avant de tester, il faut choisir ce que l'on teste. »

## Slide 4 — Périmètre (3:00–5:00)

> Dans le périmètre : l'**authentification**, tout le domaine **football** (championnats, classement, calendrier, buteurs/passes, actualités, presse, fiche équipe, match, confrontations), les **favoris** (ajout, consultation, suppression, doublon, cloisonnement, persistance), la **sécurité applicative** (JWT, brute force, entrées invalides), l'**interface** (parcours critique, erreurs, responsive) et la **V3, la CI/CD et la non-régression**.
>
> Hors périmètre : la **performance et la charge**, les **autres navigateurs** (Chromium uniquement), l'**accessibilité normée WCAG**, le **pentest / RGPD / audit d'infrastructure**, et l'intégration réelle de la campagne manuelle V1 (mode simulé).
>
> Ce découpage est assumé et écrit dans le plan de test. Il est piloté par les risques : **13 risques notés par probabilité × impact, dont 6 critiques couverts à 100 %**. La campagne compte **59 cas manuels** — 36 V1, 14 V2, 9 V3 — et **222 vérifications passantes + 4 xfail**.

## Slide 5 — Risques (5:00–6:30)

> Voici la matrice **probabilité × impact**. Les six risques critiques sont en rouge ou en or : **fuite de données entre comptes, régression du parcours favori, perte de persistance, force brute, données invalides acceptées et dépendance au fournisseur**.
>
> Pour chacun, une couverture concrète : cas manuel, test automatisé, et le cas échéant l'anomalie associée. Par exemple, R5 mène à **ANO-004** et R6 à **ANO-001 et ANO-002**, rejoués en xfail strict. Le risque fournisseur est traité par le **cache de 900 secondes**, une reprise bornée, le mode simulé de repli et le cas **ANO-005**.

## Slide 6 — Test manuel : vidéo | résultats (6:30–8:30)

**Vidéo à lancer (20–30 s) :** `videos/02-test-manuel.mp4` (ex. valeurs limites du mot de passe 7/8/9 ou ajout d'un favori).

> À gauche, un exemple de test manuel. À droite, les résultats : **59 cas exécutés** sur trois vagues, 36 en V1 sur données simulées, 14 en V2 et 9 en V3 sur données réelles. **54 sont conformes, soit 91,5 %**, et les **5 échecs** correspondent exactement aux 5 anomalies.
>
> Les techniques sont explicites : **partitions d'équivalence**, **valeurs limites** (mot de passe 7/8/9, bornes de longueur), **tables de décision** et une **session exploratoire de 45 minutes**.
>
> La campagne est organisée dans **Squash TM 15.0.3** : **25 exigences, 59 cas, 59 exécutions, 54 SUCCESS / 5 FAILURE**, avec la traçabilité **exigence → cas → exécution → anomalie**.

## Slide 7 — Tests API : vidéo | résultats (8:30–10:30)

**Vidéo à lancer (20–30 s) :** `videos/03-tests-api.mp4` (PyTest puis Newman).

> Côté API : **100 tests passants plus 4 xfail**, **18/18 endpoints** couverts, et la collection Postman qui exécute **31 requêtes et 76 assertions sur 76**, zéro échec.
>
> PyTest vérifie les **contrats JSON Schema** sur toutes les réponses football et favoris, **16 cas pilotés par les données** sur les favoris, et la **sécurité JWT** : jeton absent, malformé, `alg:none`, signature falsifiée — 401 attendu. Le scénario chaîné **ajouter → lister → supprimer** est couvert, avec des 404/422/409/401 explicites.
>
> Enfin, les quatre défauts reproductibles sont encodés en **xfail strict** (ANO-001, 002, 004, 005) : visibles dans Allure, ils ne bloquent pas la CI ; si un défaut est corrigé, le test passe en **XPASS** et force la mise à jour. ANO-003 est vérifiée manuellement.

## Slide 8 — Automatisation UI : vidéo | résultats (10:30–12:30)

**Vidéo à lancer (20–30 s) :** `videos/04-playwright.mp4`.

> Pour l'automatisation UI : **Playwright et le Page Object Model** — **27 tests, 6 suites, 7 Page Objects, aucun `waitForTimeout`**. Les suites : auth, championships, favorites, match, news, smoke.
>
> La fixture `loginAs` crée un compte unique par l'API et injecte la session une seule fois, ce qui permet de tester la déconnexion. Pour le **cloisonnement**, deux contextes navigateur distincts sont utilisés. Les attentes sont dérivées des réponses réelles de l'API et les assertions Playwright sont auto-retentées.
>
> En CI : **2 workers, 2 tentatives**, trace + capture + vidéo à l'échec. Limite assumée : **Chromium uniquement**.

## Slide 9 — Intégration continue (12:30–14:00)

> Le pipeline **QA CI** comporte **2 jobs**. **Backend unit checks** exécute les 19 tests unitaires et publie ses résultats Allure. **API and UI checks** démarre l'application avec Docker Compose en attendant les healthchecks, puis enchaîne la suite API, Newman et Playwright, agrège les résultats Allure et publie les artefacts : **allure-report, playwright-report, postman-report, allure-results-backend**, et les traces/vidéos en cas d'échec.
>
> La base est **éphémère** et les conteneurs sont détruits systématiquement (`down --volumes`). Le secret du fournisseur est dans **GitHub Secrets**, jamais dans le dépôt. Le dernier run terminé, le **#95 du 24 décembre**, est vert en **3 min 17** avec 4 artefacts.
>
> À noter : les runs du 30/12 étaient encore en file d'attente au moment de la préparation — je vérifie leur statut avant la soutenance.

## Slide 10 — Démo live (14:00–17:30)

**Déroulé live (3 min 30) :**
1. **Test ciblé** (≈ 45 s) :
   ```powershell
   cd C:\Users\MAbdo\Desktop\Football\Football
   $env:REAL_FOOTBALL_DATA='true'
   .venv-qa\Scripts\python.exe -m pytest tests\pytest\tests\test_favorites.py `
     -k "unknown_team_cannot_be_added_as_favorite" -rx -q
   ```
   → `1 xfailed` avec le motif **ANO-001**.
2. **Anomalie rejouée** (≈ 1 min 30) : `POST /api/favorites` avec `team_id = 987654321`, `team_name = "Ghost FC"`, jeton valide → **201 Created** au lieu de **422**. Ouvrir `http://localhost:5174/favorites` : la carte **Ghost FC** est visible.
3. **Pipeline & rapports** (≈ 1 min) : GitHub Actions (run en cours ou #95 vert), artefact Allure (131 résultats), Squash (54 SUCCESS / 5 FAILURE).
4. Optionnel : `npx playwright test tests/smoke.spec.js --reporter=line` (3 tests, ~6 s).

> Repli si un service ne répond pas : slides **17 à 20** (A1–A4) et dossier `soutenance/captures/`. Ne jamais laisser un écran d'erreur plus de 5 secondes.

## Slide 11 — Bilan de la campagne (17:30–18:45)

> Les chiffres clés, tous reliés à une preuve : **59 cas manuels, 91,5 % de conformité, 222 vérifications passantes plus 4 xfail, 5 anomalies dont 2 majeures, 25/25 exigences tracées et 18/18 endpoints couverts**. Squash affiche **54 SUCCESS / 5 FAILURE**. Le rapport **Allure agrégé** du run vert contient **131 résultats** : 100 tests API passants, 4 xfail et 27 tests UI.
>
> Chaque chiffre est vérifiable dans `CAMPAIGN_REPORT`, `TRACEABILITY`, `ANOMALIES`, l'artefact Allure, Squash et les captures.

## Slide 12 — Anomalies (18:45–20:00)

> **Cinq anomalies** détectées, aucune bloquante : **deux majeures** — **ANO-001** (équipe inexistante acceptée en favori) et **ANO-003** (`/health` répond OK base arrêtée) — et **trois moyennes** (ANO-002, ANO-004, ANO-005).
>
> **Quatre sur cinq sont automatisées** en xfail strict ; ANO-003 est vérifiée manuellement. Chaque fiche donne reproduction, preuve, impact et correctif proposé. Je ne les corrige pas volontairement : le livrable est la démarche QA ; corriger masquerait la preuve. Le xfail strict garantit que si un défaut est corrigé, le test passe en XPASS et oblige à mettre la campagne à jour.

## Slide 13 — Limites & risques résiduels (20:00–21:00)

> Ce que la campagne **ne couvre pas** : **Chromium uniquement**, pas de **test de charge**, **9 cas manuels** seulement sur la V3 (choix risk-based), dépendance au **fournisseur réel** (quota 10 req/min), **accessibilité non normée**. Et deux anomalies majeures restent ouvertes : **ANO-001 et ANO-003**, à corriger avant toute mise en production. Ces limites sont documentées, chiffrées et associées à un plan d'action.

## Slide 14 — Recommandations & prise de recul (21:00–22:00)

> **Priorité 1 avant production** : corriger ANO-003, ANO-001 et ANO-004. **Priorité 2** : ANO-002, ANO-005, ajouter Firefox/WebKit en CI, publier Allure sur GitHub Pages, compléter les cas manuels (erreurs réseau, pagination). **Priorité 3** : test de contrat consommateur, environnements de recette éphémères, axe-core, nettoyage de l'historique Git.
>
> Avec le recul, je mettrais la **CI en place plus tôt** et je ferais davantage de **sessions exploratoires** sur la V3.

## Slide 15 — Pour aller plus loin : Football QA Agents (22:00–24:00)

**Vidéo à lancer (≤ 2 min) :** `videos/05-agents-telegram.mp4` (`/changes → Synchroniser → /testchange` + bureau virtuel).

> Et pour aller plus loin, en **complément de la campagne**, j'ai développé un outil personnel : **Football QA Agents**. Concrètement, quand vous voulez vérifier l'état du projet, vous demandez **`/changes`** dans Telegram : il affiche les commits, les fichiers modifiés, un **diff lisible** et l'impact OpenAPI. Vous **synchronisez la stack de test**, puis **`/testchange`** rejoue uniquement ce qui a changé.
>
> C'est déclenché **à la demande** : aucun scheduler, aucune mission automatique, et **Gemini est désactivé**, donc tout est déterministe. L'outil compte **242 tests** et `ruff` passe. Le **bureau virtuel** est servi en local en lecture seule sur `127.0.0.1:5180`, et pendant les commandes `/test…` Telegram reçoit une **image live du bureau toutes les 2,5 secondes**.
>
> *(Si le jury demande si c'est demandé par l'énoncé : « Non, c'est un complément personnel ajouté en plus de la campagne. »)*

## Slide 16 — Conclusion & questions (24:00–25:00)

> Pour conclure : une démarche **complète, du risque à la preuve**, avec 25/25 exigences tracées et 18/18 endpoints couverts. Cinq anomalies réelles, documentées et reproductibles, dont quatre automatisées en xfail strict dans une CI verte. Les limites sont assumées et un plan d'action est priorisé.
>
> Et pour aller plus loin, **Football QA Agents** permet de vérifier l'état du projet à la demande depuis Telegram. Je vous remercie de votre attention et je suis prêt à répondre à vos questions — les slides de secours A1–A4 sont disponibles.

---

## Consignes de présentation

- **Ne jamais afficher** `.env`, un jeton ou un secret.
- **QR code CV** : ne pas le projeter tant qu'il pointe vers un fichier local ; utiliser un lien public.
- **Vidéos** : lancer chaque vidéo au bon moment, pas en arrière-plan ; si une vidéo ne se lance pas, passer à la capture correspondante et continuer.
- **Chronomètre** : si la démo live déborde, couper l'option Playwright puis la visite Squash ; garder l'anomalie ANO-001 et la CI.
- **Question piège sur les chiffres** : Football = Allure **131 résultats** et Playwright **27 tests UI**. Les repères « 59 résultats Allure » et « 11 scénarios UI » appartiennent à la mission de référence de Football QA Agents.
