# Audit du dépôt vitrine genai4sc-showcase

Date : 02/12/2026 — branche revue-0212 (commit 7432087), branche par défaut `main` (a0e6b50), page https://ingevision.cloud/?lang=en&p=genai4sc

## Première impression GitHub (README rendu)

- [Haute] Le README de `main` n'a aucun visuel : pas d'image, de GIF, de capture ni de schéma, alors qu'il présente des agents n8n, des terminaux web et une galerie de vote — README.md:1-43 (aucun `![`) — mettre une capture animée de la démo n8n et un schéma d'architecture juste sous le titre.
- [Haute] La meilleure version est restée sur une branche non fusionnée : `refonte` (8 commits d'avance, 0 de retard, aucune PR) ajoute docs/demo.webp, docs/architecture.svg, une date et un pied d'auteur, mais les visiteurs voient `main` — `gh api repos/anthohunt/genai4sc-showcase/compare/main...refonte` (ahead_by 8) — relire puis fusionner `refonte` dans `main` et supprimer la branche.
- [Haute] Aucune démo consultable : pas de vidéo ni de lien de démo, et la page projet affiche « Live: No ». Les liens Google Drive vers la vidéo ont été retirés de `refonte` (f08a803) sans être remplacés — README.md:1-43 ; https://ingevision.cloud/?lang=en&p=genai4sc (encart « At a glance ») — héberger la vidéo de 1 min 31 sur ingevision.cloud ou YouTube et la lier sous l'image de démo.
- [Moyenne] Le topic `claude-code` n'est justifié nulle part sur `main` : le README dit seulement « a coding agent », sans jamais nommer Claude Code — README.md:19 ; README.fr.md:19 — nommer Claude Code dans la session 3 (comme le fait `refonte`) ou retirer le topic.
- [Moyenne] Le sigle GenAI4SC n'est jamais développé (Generative AI for Supply Chain ?) — README.md:7 ; README.fr.md:7 — le développer dans le titre ou dans la première phrase.
- [Moyenne] La structure vient d'une fiche de portfolio, pas d'un README : sur GitHub, un recruteur voit d'abord le sélecteur de langue, une ligne de liens puis un avertissement, avant le titre — README.md:1-7 — mettre le H1 et une accroche d'une phrase en tête, et descendre les liens d'auteur en pied de page (comme sur `refonte`).
- [Moyenne] Jargon non expliqué : MCP, `ttyd`, Traefik, embeddings, « light pipeline », et RAG résumé en « document base » — README.md:17, 19, 39-41 — ajouter une parenthèse de 3 à 5 mots par terme, ou un mini-glossaire.
- [Moyenne] La section « What is public » répète l'avertissement de la ligne 5, et « This page is public » parle d'une « page » sur GitHub (formulation reprise du site) — README.md:5, 32-34 ; README.fr.md:34 « Cette fiche est publique » — supprimer la section ou la fusionner avec l'avertissement.
- [Moyenne] Topics incomplets : rien sur rag, multi-agent, llm, generative-ai, education, groq, tavily ou mcp, alors que ces sujets sont au cœur du README ; `showcase` n'apporte rien à la recherche — `gh api repos/anthohunt/genai4sc-showcase` (topics) — remplacer `showcase` par `multi-agent` et ajouter `rag`, `generative-ai` et `education`.
- [Basse] La description promet « without writing code », mais la session 3 fait travailler un agent de programmation dans un terminal, sans dire que ce sont les élèves qui le pilotent sans coder — description GitHub ; README.md:19 — préciser « the coding agent writes the code ».
- [Basse] Franglais dans README.fr.md : « supply chain », « workflows », « embeddings », et le calque « histoires utilisateur » — README.fr.md:9, 19, 26, 39 — garder les termes du métier mais les mettre en italique, ou écrire « récits utilisateur (user stories) ».
- [Basse] L'URL du site dans le README et dans le champ homepage n'est pas l'URL canonique déclarée par la page (`https://ingevision.cloud/en/?p=genai4sc`) — README.md:3 ; balise `<link rel="canonical">` de la page — utiliser l'URL canonique partout.

## Lecture en 30 s (recruteur puis développeur)

- [Haute] Le sondage est cité sans source, et la formulation de `main` gonfle le résultat : « 100% rate … as excellent », alors que `refonte`, après le commit « fix facts », écrit « all agree … excellent (55% strongly) ». C'est en plus une enquête sur le cours entier (11 répondants), pas sur les 3 sessions d'Anthony — README.md:30 ; README.fr.md:30 ; commit 332ee71 « Showcase: fix facts and visuals after review » — reprendre la formulation exacte de `refonte` et préciser « whole-course survey, all instructors ».
- [Haute] Le rôle d'Anthony reste ambigu : « two of them co-taught » ne nomme ni le co-animateur ni les sessions concernées, et « Course delivered in full: 9 sessions » peut laisser croire qu'il a donné les 9 sessions — README.md:9, 24 — ajouter « Mon rôle » : sessions 1 et 2 avec X, session 3 seul, et les 6 autres sessions données par d'autres intervenants.
- [Moyenne] Aucune date ni aucun établissement : on ne sait ni quand le cours a eu lieu, ni pour quelle école ou quel programme « international ». Seule l'adresse mines-albi.fr des commits de `refonte` le laisse deviner — README.md:9 ; `git log` refonte (f08a803…7e65c7d) — ajouter « printemps 2026, en ligne, pour <programme / établissement> ».
- [Moyenne] Pas de schéma d'architecture sur `main` : la pile technique est une liste à plat, sans dire qui appelle quoi (n8n → Groq/Tavily, terminaux → agent) — README.md:36-43 — fusionner docs/architecture.svg depuis `refonte`.
- [Moyenne] Aucune limite ni aucun retour critique : 2 avis neutres sans explication, ni coût, ni panne, ni leçon tirée, alors que `refonte` mentionne au moins l'arrêt des serveurs — README.md:30 — ajouter 2 ou 3 puces « Ce que je changerais ».
- [Basse] Des chiffres de matériel sans détail ni preuve (19 workflows, 21 diapositives, « tutorials and exercise videos ») : rien n'est montré, pas même une capture — README.md:26-28 — joindre une capture d'un workflow et de la diapositive de titre.
- [Basse] Le vocabulaire des groupes prête à confusion : « Four web terminals, one per group » à côté de « six teams » (des équipes d'agents, pas d'élèves) — README.md:18, 26-27 — écrire « six agent teams ».

## Structure, données personnelles et historique

- [Haute] Un fichier de configuration personnel d'outil IA est publié sur une branche publique : `.claude/settings.json` active `bypassPermissions` avec Bash, Write et WebFetch tous autorisés. C'est un mauvais signal sécurité pour un ingénieur IA — .claude/settings.json:3-13 (branche revue-0212, commit 7432087) — retirer ce fichier du dépôt public (ou l'ajouter à .gitignore) et supprimer la branche `revue-0212` après la revue.
- [Moyenne] Trois identités d'auteur différentes dans l'historique public, dont l'adresse institutionnelle anthony.hunt@mines-albi.fr — `git log` : e5e6d32 « Anthony <…noreply> », f08a803 <anthony.hunt@mines-albi.fr>, 7432087 <anthony@ingevision.cloud> — fixer une identité unique (noreply GitHub) et utiliser un .mailmap ; ne réécrire l'historique que si l'adresse de l'école ne doit pas être publique.
- [Moyenne] Les identifiants de deux fichiers Google Drive restent dans l'historique public, alors que le commit f08a803 les a retirés exprès (« plus de lien vers Google Drive ») — commits 7e65c7d, 332ee71, 9c7568b sur `refonte` (drive.google.com/file/d/1bJ8uv2e…, 1XMN-ABYp…) — restreindre le partage de ces fichiers sur Drive (impossible de tester leur accès d'ici, le proxy bloque drive.google.com).
- [Moyenne] Branches de travail laissées publiques (`refonte`, `revue-0212`), alors que la seule branche utile est `main` — `gh api repos/anthohunt/genai4sc-showcase/branches` — fusionner ou supprimer.
- [Basse] Messages de commit en deux langues : « README : plus de lien vers Google Drive pour les vidéos » au milieu de messages en anglais — commit f08a803 — écrire les messages en anglais.
- [Basse] L'adresse anthony@ingevision.cloud est exposée dans un fichier versionné. Elle est déjà publique dans le pied de page du site, donc le risque est faible, mais elle n'a rien à faire dans .claude/settings.json — .claude/settings.json:17-19 — sortir les variables d'identité du dépôt.

## Code, CI et tests

- [Moyenne] Aucune CI, même minimale, pour un dépôt dont tout le contenu est fait de liens et de Markdown : rien ne vérifie les liens morts ni la parité des deux README — absence de .github/workflows — ajouter une action GitHub avec lychee (vérification des liens) et markdownlint, plus un script qui compare les titres de README.md et README.fr.md.
- [Basse] Le dépôt ne contient aucun code, et le README ne dit pas ce qu'un développeur peut réutiliser (exemple de workflow n8n anonymisé, prompt d'un sous-agent) — README.md:34 — publier un extrait anonymisé, par exemple un workflow d'exercice en JSON sans clés.

## Licence, releases et paramètres

- [Moyenne] Aucune licence ni mention de droits : rien ne dit si le texte et les images (ceux de `refonte`) peuvent être réutilisés. Profil communautaire à 28 % — `gh api …/community/profile` (license null, health 28) — ajouter une licence CC BY 4.0 pour le texte, ou une mention « All rights reserved ».
- [Basse] Aucune release ni aucun tag, alors que le cours a une édition datée — `gh api …/releases` → 0 — créer un tag `edition-2026` après la fusion de `refonte`.
- [Basse] Tickets, wiki et discussions sont désactivés et le README ne donne aucun moyen de contact (pas d'e-mail ; LinkedIn seulement) — `gh api repos/…` (has_issues false) — ajouter une ligne « Contact » qui renvoie vers la page Contact du site.

## Cohérence avec la page en ligne

- [Moyenne] L'aperçu de partage de la page GenAI4SC montre un autre projet : og:image pointe vers l'affiche « La boucle / Kev » — https://ingevision.cloud/?lang=en&p=genai4sc (og:image = /fiches/boucle/assets/boucle-poster-en.jpg) ; https://ingevision.cloud/?p=genai4sc (og:image = /videos/boucle-poster.jpg) — utiliser https://ingevision.cloud/img/genai4sc.webp ou une affiche dédiée.
- [Moyenne] Un visuel du projet existe déjà sur le site mais n'est utilisé ni par le README ni par la page — https://ingevision.cloud/img/genai4sc.webp (200, 1000×625, captures n8n et rapport « RichKids »), absent du HTML de la page — l'utiliser comme bannière, en version anglaise pour README.md.
- [Basse] La page intègre le README de `main` (l'ancien) : toute correction faite seulement dans `refonte` n'apparaît pas sur le site — balise `<template id="gm-genai4sc">` de la page, texte identique à README.md — fusionner, puis vérifier que la page se met à jour.
- [Basse] Le rôle n'est pas formulé pareil des deux côtés : la page dit « I prepared and taught 3 of the 9 sessions » sans parler du co-enseignement, le README dit « two of them co-taught » — meta description de la page ; README.md:9 — harmoniser la formulation.

## Comparaison avec des dépôts de cours réputés

- [Moyenne] Face à microsoft/ai-agents-for-beginners (README avec 33 images, badges, LICENSE) — https://github.com/microsoft/ai-agents-for-beginners —, à huggingface/agents-course (bannière, tableau des unités, LICENSE) — https://github.com/huggingface/agents-course — et à DataTalksClub/llm-zoomcamp (sections « Syllabus », « Instructors », « Testimonials ») — https://github.com/DataTalksClub/llm-zoomcamp —, il manque ici un tableau des sessions avec objectifs, une section « Instructors » qui distingue les rôles et des témoignages sourcés — README.md:15-30 — présenter les sessions en tableau (session, objectif, outil, rôle d'Anthony) et citer 1 ou 2 verbatims anonymisés du sondage.

## Liens testés (02/12/2026)

- [Basse] https://ingevision.cloud/?lang=en&p=genai4sc → 200 ; https://ingevision.cloud/?p=genai4sc → 200 ; lien vers README.fr.md → 200. Je n'ai pas pu tester https://www.linkedin.com/in/anthony-hunt-3948a9196 ni https://github.com/anthohunt depuis l'environnement d'audit : le proxy les refuse (403), et LinkedIn renvoie de toute façon souvent 999 aux robots. À vérifier à la main dans un navigateur — README.md:3 ; README.fr.md:3 — garder une vérification automatique des liens dans la CI, en excluant linkedin.com.

## Ce qui va bien

- Deux README complets et fidèles l'un à l'autre (même structure, mêmes chiffres), avec un sélecteur de langue clair en tête.
- Le caractère vitrine est dit honnêtement dès la première ligne. Description, homepage et topics sont renseignés, et le site renvoie bien vers le dépôt.
- Le fond est concret et chiffré (3 sessions, 19 workflows, 6 sous-agents, 11 répondants), et le principe « partir de la décision métier » est un bon angle pédagogique.
