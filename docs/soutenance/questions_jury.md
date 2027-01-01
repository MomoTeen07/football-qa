# Questions probables du jury — réponses prêtes

> **Règle de réponse** : 20–40 secondes, répondre à la question posée puis s'arrêter. Si la question porte sur un chiffre, citer la source (`docs/CAMPAIGN_REPORT.md`, `TRACEABILITY.md`, `ANOMALIES.md`, artefact Allure, Squash).
>
> **Point de vigilance chiffres** : pour le livrable **Football**, Allure = **131 résultats** (100 API + 4 xfail + 27 UI) et Playwright = **27 tests UI** en 6 suites. Les repères « 59 résultats Allure » et « 11 scénarios UI » sont ceux de la **mission de référence de Football QA Agents** (21 sondes + 27 API + 11 UI). Ne pas les attribuer à la campagne Football.

---

## 1. Fondamentaux ISTQB

### Qu'est-ce qu'un test basé sur les risques ?
On classe les risques par **probabilité × impact**, puis on alloue l'effort de test en priorité aux risques les plus critiques. Ici, **13 risques notés de 1 à 9** ; les **6 risques ≥ 6** sont couverts par des tests manuels et automatisés. C'est ce qui justifie aussi de ne pas lancer 200 cas manuels sur la V3.

### Différence entre erreur, défaut et défaillance ?
- **Erreur** : l'humain qui se trompe (par exemple considérer qu'un `team_id` fourni par le client est fiable).
- **Défaut** : la manifestation dans le code (`FavoriteCreate` ne vérifie pas le référentiel).
- **Défaillance** : l'effet observable (un favori « Ghost FC » est créé et affiché).

### Vérification ou validation ?
**Vérification** : « a-t-on construit le produit correctement ? » → contrats JSON Schema, validation des entrées, codes 4xx. **Validation** : « a-t-on construit le bon produit ? » → parcours utilisateur, valeur métier des favoris et du tableau de bord. Les deux sont dans la campagne.

### Critères d'entrée et de sortie ?
**Entrée** : application démarrée et saine, données disponibles, suites installées, commit figé. **Sortie** : 100 % des tests automatisés verts (hors xfail documentés), 0 échec Postman, anomalies majeures documentées et reproductibles, traçabilité complète, CI verte, campagne Squash alignée (54/5).

### Qu'est-ce qu'une valeur limite ? Pourquoi 7/8/9 ?
La limite basse du mot de passe est 8. On teste **7** (juste en dessous → refusé 422), **8** (limite → accepté 201) et **9** (juste au-dessus → accepté). Cela détecte les erreurs de comparaison `<` au lieu de `<=`. Même logique pour les noms (1/2/3 et 100/101) et `team_crest` (500/501).

### Gravité vs priorité ?
La **gravité** est l'impact métier ; la **priorité** est l'ordre de correction décidé. Exemple : ANO-002 est de gravité moyenne (pas d'XSS constatée, contexte `<img>`) mais priorité moyenne ; ANO-004 est de gravité moyenne mais priorité **haute** (risque d'usurpation par force brute).

### Qu'est-ce qu'un oracle ? Comment sont gérés les tests ?
L'**oracle** est le mécanisme qui dit ce qu'est le résultat attendu. Pour l'UI, les attentes Playwright sont dérivées des **réponses réelles de l'API** (pas de valeurs codées en dur) ; pour l'API, ce sont les schémas JSON Schema et les codes HTTP documentés ; pour le manuel, le résultat attendu est écrit dans chaque cas avant exécution.

### Pourquoi ne pas tout tester ?
Le test exhaustif est impossible et l'énoncé demande justement des **choix pertinents et justifiés**. La campagne couvre 100 % des exigences (25/25), 100 % des endpoints (18/18) et 100 % des risques critiques (6/6), avec un dosage assumé : 9 cas manuels V3 ciblés par les risques + les suites automatisées rejouées à chaque CI.

### Qu'est-ce qu'un test exploratoire ?
Une session chronométrée et guidée par les risques, sans script préétabli. Ici : **1 session de 45 min** sur les zones grises (erreurs réseau, données limites, navigation, mobile). C'est une limite documentée : une seule session ; il en faudrait davantage par itération.

---

## 2. Application, périmètre et choix

### Pourquoi cette application ?
Football QA est une application web réelle avec interface React, API REST FastAPI authentifiée (JWT), PostgreSQL 16, règles métier (favori unique, cloisonnement des comptes, persistance), exécutable localement via Docker, à budget 0 €, avec un accès licite. Le choix a été **soumis au formateur et validé avant le début des travaux** ; la correspondance critère par critère est dans le `README.md` et `TEST_PLAN.md` § 1.1.

### Quel est le périmètre exact ?
**Dans le périmètre** : authentification, football (championnats, classement, calendrier, buteurs/passes, actualités, presse, fiche équipe, match, confrontations), favoris, sécurité applicative (JWT, cloisonnement, robustesse), interface, V3, CI/CD, non-régression. **Hors périmètre** : performance/charge, multi-navigateurs, accessibilité normée WCAG, pentest, RGPD, audit d'infrastructure.

### Pourquoi seulement Chromium ?
Coût d'exécution et budget 0 €. Playwright supporte Firefox et WebKit : les ajouter est surtout un changement de configuration, prévu en priorité 2. C'est une **limite assumée** et documentée.

### Pourquoi seulement 9 cas manuels en V3 ?
Approche **risk-based** : les 9 cas ciblent les parcours nouveaux et les risques critiques (prochains matchs, fiche équipe, tableau de bord favoris, match/confrontations, responsive, non-régression réelle). Le reste du périmètre V3 est couvert par les suites automatisées. L'énoncé valorise les choix justifiés, pas le volume.

### Pourquoi les anomalies ne sont-elles pas corrigées ?
Le livrable est la **démarche QA**, pas une nouvelle version de l'application. Corriger masquerait la preuve et sortirait du périmètre validé. Les défauts sont documentés, reproductibles, et rejoués par des tests `xfail(strict=True)` — si un défaut est corrigé plus tard, le test passe en XPASS et force la mise à jour de la campagne.

### Comment l'application gère-t-elle les données réelles et le quota ?
Le fournisseur football-data.org est en plan gratuit (**10 requêtes/minute**). Le service met en cache (`FOOTBALL_CACHE_TTL_SECONDS`, **900 s en CI**), fait une **reprise bornée** sur les 5xx transitoires, et le **mode simulé** reste disponible pour le hors-ligne et les tests unitaires. V2/V3 et les suites automatisées tournent en données réelles ; V1 en mode simulé.

### Que se passe-t-il si l'API externe tombe pendant la démo ou la CI ?
Le cache absorbe les appels répétés ; les 5xx transitoires sont retentis un nombre borné de fois ; le mode simulé permet de continuer hors ligne. Limite assumée : une indisponibilité prolongée du fournisseur peut rendre la CI rouge — c'est documenté, et le mapping d'erreur fournisseur est imparfait (**ANO-005**).

### Comment les données de test sont-elles isolées / gérées (RGPD) ?
Les tests créent leurs **propres comptes** avec des adresses `@example.com` et des mots de passe de test ; aucune donnée de production ni donnée personnelle réelle n'est utilisée. Le dépôt ne contient aucun secret (`.env` ignoré, `FOOTBALL_API_TOKEN` dans GitHub Secrets). Pour l'annexe agents, la stack de test isolée (8002/5175/5434) n'écrit jamais dans la base réelle.

---

## 3. Outils et technique

### Pourquoi Playwright plutôt que Selenium ?
Attentes auto-retentées (moins de tests instables), **trace viewer** et vidéos intégrés, parallélisation native, installation simple en CI, gratuit. Selenium est plus verbeux et demande une gestion manuelle des attentes.

### Qu'apporte le Page Object Model ?
7 Page Objects centralisent les sélecteurs et les actions ; les tests sont plus lisibles, la maintenance est localisée, et les fixtures sont réutilisées. Un changement d'UI se corrige dans une page, pas dans 27 tests.

### Comment gérez-vous les tests instables (flaky) ?
Assertions auto-retentées, **timeout explicite 7 s**, aucun `waitForTimeout`, 2 workers en CI, **2 tentatives** en CI, traces + captures + vidéos uniquement en cas d'échec pour diagnostiquer. En local, les tests sont reproductibles et déterministes (oracle API).

### Pourquoi PyTest + JSON Schema plutôt que des tests codés en dur ?
`parametrize` permet des tests pilotés par les données (16 cas favoris), JSON Schema rend le contrat explicite et lisible, et l'intégration Allure donne un rapport par test. C'est plus maintenable et plus fiable qu'une suite de `assert` sur des valeurs figées.

### Pourquoi Postman/Newman en plus de PyTest ?
L'énoncé impose une collection Postman ou Bruno avec un scénario chaîné. Postman est importable, lisible par le jury, et **Newman** l'exécute en CLI et en CI. Bruno avait été envisagé puis écarté après validation du choix Postman. La collection fait **31 requêtes / 76 assertions**.

### Pourquoi Allure en plus des rapports natifs ?
Allure agrège **PyTest et Playwright** dans un rapport unique, avec sévérités, historique et étapes. En CI, le rapport est publié comme artefact (`allure-report`) et les résultats backend dans `allure-results-backend`. Le rapport agrégé du run #95 contient **131 résultats**.

### Pourquoi Squash TM ?
Outil de gestion imposé par l'énoncé (JIRA/Xray ou Squash TM). Squash TM 15.0.3 porte la traçabilité **exigence → cas → exécution → anomalie** : 25 exigences, 59 cas, 59 exécutions, 54 `SUCCESS` / 5 `FAILURE`. Les documents `docs/` restent la source de vérité versionnée.

### Qu'est-ce que `xfail(strict=True)` et pourquoi pas `skip` ?
`skip` masquerait le défaut. `xfail` exécute le test, attend l'échec et l'affiche dans le rapport avec la référence ANO-xxx. En mode `strict`, si le test passe alors qu'il était censé échouer (défaut corrigé), il devient **XPASS** et la CI échoue : cela oblige à mettre la campagne à jour. C'est un garde-fou, pas une triche.

### Comment savez-vous que l'API est isolée entre comptes ?
Le jeton JWT porte l'identifiant utilisateur ; toutes les requêtes sur les favoris filtrent sur `user_id`. C'est testé côté API (liste vide pour B, suppression croisée en 404) et côté UI avec **deux contextes navigateur distincts**.

### Comment sont testés les jetons JWT ?
Cas de sécurité : jeton absent, jeton malformé, `alg: none`, signature falsifiée (modification du `sub` sans recalcul), expiration. Tous doivent renvoyer **401**. Couvert en PyTest, Postman et via des cas manuels `TC-SEC-01..04`.

---

## 4. Anomalies et résultats

### Détaillez les 5 anomalies.
| ID | Défaut | Gravité / priorité | Détection |
|---|---|---|---|
| ANO-001 | Équipe inexistante acceptée en favori (201 au lieu de 422) | Majeure / Haute | TC-SEC-08 + xfail strict |
| ANO-002 | `team_crest` accepte n'importe quel schéma (ex. `javascript:alert(1)`) | Moyenne / Moyenne | TC-SEC-09 + xfail strict |
| ANO-003 | `/health` répond 200 alors que la base est arrêtée | Majeure / Haute | TC-SEC-10, vérification manuelle |
| ANO-004 | Aucune limitation des tentatives de connexion (12 × 401, aucun 429) | Moyenne / Haute | TC-SEC-05 + xfail strict |
| ANO-005 | Équipe inconnue en données réelles → 502 au lieu de 404 | Moyenne / Moyenne | TC-V3-09 + xfail strict |

### Comment reproduire ANO-001 en une commande ?
`POST /api/favorites` avec `{"team_id":987654321,"league_code":"PL","team_name":"Ghost FC"}` et un jeton valide → **201 Created** au lieu de 422. La procédure complète est dans `docs/ANOMALIES.md` § ANO-001 et dans la checklist de démo.

### Comment reproduire ANO-003 ?
Démarrer l'application, puis `docker compose stop db`, appeler `GET /health` : il répond encore `200 {"status":"ok"}` alors qu'une inscription échoue en 500. Attendu : `/health` doit renvoyer `503` si la base est indisponible.

### Pourquoi 5 anomalies seulement ? / Densité ?
Le périmètre est ciblé sur les risques critiques ; la densité est de **0,085 anomalie par cas** (5/59), cohérente avec une application simple. L'énoncé précise que la qualité de la démarche prime sur le volume. 4 anomalies sur 5 sont automatisées et rejouées à chaque CI — ce qui est la vraie valeur.

### Quelles anomalies sont automatisées ?
**ANO-001, ANO-002, ANO-004, ANO-005** sont rejouées par des tests `xfail(strict=True)` et visibles dans Allure. **ANO-003** est vérifiée manuellement en arrêtant la base (arrêt de service), car elle nécessite de couper un conteneur.

### Quels sont les risques résiduels les plus élevés ?
**ANO-001** (favoris incohérents, liens morts, voire usurpation d'affichage) et **ANO-003** (panne de base non détectée par la supervision et `docker compose --wait`). Tous deux sont classés **Élevé** dans `CAMPAIGN_REPORT.md` et à corriger **avant production**. Viennent ensuite la force brute (ANO-004, moyen) et les risques fournisseur / mono-navigateur / absence de charge (moyens).

### Les chiffres clés à citer sans hésiter ?
- **59** cas manuels (36 V1 + 14 V2 + 9 V3), **54** conformes = **91,5 %**, **5** anomalies.
- **222** vérifications passantes + **4** xfail = **226** (19 backend + 100 API + 27 UI + 76 assertions Postman ; 31 requêtes Postman).
- **25/25** exigences tracées, **18/18** endpoints couverts, **6/6** risques critiques.
- Squash : **25** exigences, **59** cas, **59** exécutions, **54 SUCCESS / 5 FAILURE**.
- Allure agrégé : **131** résultats ; Playwright : **27** tests / **6** suites / **7** Page Objects ; CI : **2 jobs**.

---

## 5. CI/CD et qualité

### Votre CI est verte alors que 4 tests échouent : n'est-ce pas de la triche ?
Non. Les 4 tests sont des `xfail(strict=True)` : ils s'exécutent, leur échec est déclaré attendu et documenté (ANO-001, 002, 004, 005), et visible dans Allure. La CI mesure la **non-régression** (aucun nouvel échec inattendu), pas l'absence de défauts connus. Si un défaut est corrigé, le test passe en XPASS strict et la CI devient rouge pour forcer la mise à jour.

### Que fait exactement le pipeline ?
Deux jobs : `Backend unit checks` (19 tests unitaires, artefact `allure-results-backend`) et `API and UI checks` (Docker Compose `--wait`, PyTest API 100 + 4 xfail, Newman 31/76, Playwright 27, génération Allure, artefacts `allure-report`, `playwright-report`, `postman-report`, et `playwright-test-results` si échec). Les conteneurs sont arrêtés et les volumes supprimés systématiquement (`down --volumes`).

### Pourquoi les derniers runs GitHub Actions sont-ils « queued » ?
Au moment de la préparation, les runs du 30/12 étaient en file d'attente côté GitHub Actions. Le dernier run **terminé** est le **#95 du 24/12/2026**, vert (2 jobs, 3 min 17 s, 4 artefacts). Avant la soutenance, vérifier via `gh run list` que la file s'est vidée ; sinon montrer le run #95 et le dire honnêtement.

### Comment sont protégés les secrets ?
`.env` est ignoré par Git ; le secret `FOOTBALL_API_TOKEN` est stocké dans **GitHub Secrets** et injecté uniquement dans le workflow. JWT de CI factice dans le workflow. Aucun secret n'est journalisé ni affiché dans les rapports ; Football QA Agents ajoute une rédaction des secrets dans les logs et les rapports.

### Comment la CI est-elle reproductible localement ?
Ce sont les mêmes commandes : `docker compose up -d --wait`, PyTest, Newman, Playwright, Allure. Les versions sont verrouillées (`backend/requirements.txt`, `package-lock.json`, `tests/playwright/package-lock.json`). La CI utilise Python 3.12 et Node 22 ; le local Python 3.12.10 / Node 20.10.0.

---

## 6. Limites, prise de recul et améliorations

### Quelles sont les limites de votre campagne ?
Mono-navigateur (Chromium), absence de tests de performance/charge, 9 cas manuels seulement sur la V3, dépendance au fournisseur réel (quota 10 req/min, 5xx), accessibilité non auditée WCAG, une seule session exploratoire, historique Git initial imparfait. Toutes sont documentées avec un plan d'action.

### Quelle est votre plus grande faiblesse ?
La **couverture mono-navigateur** et l'**absence de tests de performance** : elles sont documentées et chiffrées. Côté méthode, je mettrais la CI en place plus tôt et je ferais davantage de sessions exploratoires sur la V3.

### Que feriez-vous en priorité si vous aviez une semaine de plus ?
1) Corriger ANO-003, ANO-001, ANO-004 avant production. 2) Corriger ANO-002 et ANO-005. 3) Ajouter Firefox/WebKit en CI et publier Allure sur GitHub Pages. 4) Compléter les cas manuels (erreurs réseau, pagination) et lancer une campagne k6/Locust.

### Comment améliorer la couverture sans exploser le budget ?
Étendre la configuration Playwright à Firefox/WebKit (coût marginal : quelques minutes de CI), publier Allure sur GitHub Pages (gratuit pour un dépôt public), ajouter un test de contrat consommateur (OpenAPI/Pact) et axe-core pour l'accessibilité. Tous les outils sont open source.

---

## 7. Pour aller plus loin — Football QA Agents (`football-qa-agents`)

### Pourquoi présenter Football QA Agents ?
C'est un **complément personnel** que j'ai développé en plus de la campagne : il montre une autre facette de la démarche QA, l'orchestration de missions de test par agents, déclenchées explicitement, avec preuves conservées localement. Il n'est pas nécessaire à la campagne Football QA ; si le jury demande si c'est demandé par l'énoncé, la réponse est simple : non, c'est un ajout personnel.

### Que fait le système, en une phrase ?
Une commande Telegram explicite (`/changes`, `/testapi`, `/testui`, `/testall`, `/testchange`…) devient une mission : planification → analyse API → conception → exécution API/UI → rapport Markdown, JSON et Allure 2, sur une **stack de test isolée** (8002/5175/5434).

### Combien d'agents et comment est-ce orchestré ?
**8 agents** : 1 manager QA + 7 spécialistes (QA Analyst, Test Designer, API Tester, API Automation, UI Automation, DevOps, QA Reporter). Orchestration **LangGraph**, état SQLite en WAL, reprise après interruption, 242 tests système et `ruff` vert.

### Qu'est-ce que `/changes` et `/testchange` ?
`/changes` compare le dépôt cible à la dernière référence enregistrée : commits, fichiers modifiés, extrait de diff lisible, diff OpenAPI, recommandation et plan, avec boutons **Synchroniser la stack de test**, **Ignorer**, **Voir le diff complet**. Après synchronisation, `/testchange` teste **uniquement** les changements en attente (API, UI ou les deux) et refuse si la stack est en retard.

### Pourquoi Gemini est-il désactivé ?
Pour avoir un système **déterministe, hors ligne, sans clé et à budget 0 €**. Gemini est conservé dans le code comme référence mais désactivé ; toutes les analyses et plans sont déterministes. Football QA Agents tourne sans réseau et sans clé.

### Comment fonctionne l'image live Telegram ?
Pendant `/testapi`, `/testui`, `/testall`, `/testchange`, `/testanalyst`, `/testdesign` et `/approve`, le bot envoie une **photo du bureau virtuel** puis la remplace toutes les **2,5 s** (réglable via `OFFICE_IMAGE_INTERVAL_SECONDS`, désactivable avec `OFFICE_LIVE_IMAGE=false`). Légende : étape, %, temps écoulé. Si la capture échoue, la progression texte continue et la mission n'est pas bloquée.

### Le bureau virtuel est-il exposé sur le réseau ?
Non : il écoute uniquement sur la **boucle locale** (`127.0.0.1:5180`), en **lecture seule**, avec SSE limité (12 flux simultanés par défaut, 503 au-delà). Aucune exposition réseau, aucune écriture depuis le navigateur.

### Quelles sont les limites de Football QA Agents ?
- **Non reproductible en l'état** : le compose de test construit l'application cible depuis `../../Football`, absent du dépôt public. C'est le premier point de la feuille de route.
- Conçu pour un **usage local mono-utilisateur**, pas un déploiement partagé.
- Aucun scheduler, aucune mission automatique : tout part d'une commande explicite ; le texte libre est refusé ; toute action sensible (Git, PR, publication) exige `/approve`.
- Les chiffres **59 résultats Allure** et **11 scénarios UI** viennent de la mission de référence de Football QA Agents (21 sondes + 27 tests API + 11 scénarios UI), pas de la campagne Football.

---

## 8. Questions pièges / mises en situation

### « Votre application a été développée par vous : n'est-ce pas trop facile ? »
L'énoncé demande une application réelle avec interface, API authentifiée, persistance et règles métier, soumise au formateur et validée. Football QA n'est pas un mock : elle a une vraie base, de vrais parcours, des données externes et des défauts réels. Le choix a été validé avant le début des travaux, et le code applicatif n'a pas été corrigé après la campagne.

### « Pouvez-vous rejouer l'anomalie devant nous, maintenant ? »
Oui : le POST avec `Ghost FC` répond 201 au lieu de 422, la carte s'affiche dans `Mes favoris`, et le test `test_unknown_team_cannot_be_added_as_favorite` est en `xfail` avec le motif ANO-001. Voir slide 10 et `checklist_demo_live.md`.

### « Si je corrige ANO-001, que se passe-t-il dans votre CI ? »
Le test `xfail(strict=True)` devient **XPASS** et la CI échoue volontairement : il faut alors retirer le marqueur xfail et mettre à jour la documentation/campagne. C'est le comportement attendu et souhaitable.

### « Montrez-moi le code d'un test xfail. »
Le test est dans `tests/pytest/tests/test_favorites.py` (`test_unknown_team_cannot_be_added_as_favorite`), marqué `@pytest.mark.xfail(strict=True, reason="ANO-001 …")`. On peut l'ouvrir dans l'éditeur.

### « Que se passe-t-il si la base est indisponible au démarrage de la CI ? »
`docker compose up --wait` se base sur les healthchecks ; le backend ne démarre pas tant que PostgreSQL n'est pas prêt. En revanche, si la base tombe **après** démarrage, `/health` reste mensonger : c'est ANO-003, non corrigée.

### « Comment savez-vous que la couverture est suffisante ? »
Chaque exigence est tracée vers au moins un cas et un test automatisé dans `TRACEABILITY.md` ; 25/25 exigences, 18/18 endpoints, 6/6 risques ≥ 6, 1/1 parcours critique UI. Ce n'est pas une couverture exhaustive du code, mais une couverture **justifiée par les risques** et les exigences.

### « Pourquoi le rapport Allure ne montre-t-il pas 59 résultats ? »
Parce que 59 est le nombre de **cas manuels** (campagne Squash). Le rapport Allure agrégé du run #95 contient **131 résultats** : 100 tests API passants, 4 xfail et 27 tests UI Chromium. Les 59 résultats Allure et 11 scénarios UI appartiennent à la mission de référence de Football QA Agents — c'est une distinction importante.

### « Le tag livré est-il bien sur le commit final ? »
Le livrable de référence est `main` au commit `6d55596`, avec le tag `v3.1.1-campagne-finale`. Les travaux de démonstration (PR #30) ont été annulés par revert (PR #31) ; les deux dépôts sont propres. Les captures et le présent support sont dans `soutenance/`, hors dépôts Git.
