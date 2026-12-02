# Revue du 02/12/2026 : genai4sc-showcase (terminée)

- Branche : https://github.com/anthohunt/genai4sc-showcase/tree/revue-0212 (rien n'est fusionné dans `main`)
- CI verte (tests + vérification des liens) : https://github.com/anthohunt/genai4sc-showcase/actions/runs/46907255856
- Audit complet : [docs/audit-0212.md](audit-0212.md) (36 critiques, écrites par un agent neuf en lecture seule)

## Ce qui a été fait sur `revue-0212`

1. Fusion de ta branche `refonte` (8 commits : vraie démo animée `docs/demo.webp`, schéma `docs/architecture.svg`, date, chiffres corrigés, pied d'auteur). C'était la critique principale de l'audit : la bonne version dormait sur une branche jamais fusionnée. J'ai vérifié les 10 images de `demo.webp` : ce sont de vraies captures (n8n, diapositives, sorties de Claude Code), sans nom, e-mail ni clé.
2. README EN et FR :
   - rôle précisé : 3 sessions sur 9, deux d'entre elles en binôme, les six autres données par d'autres intervenants ;
   - Claude Code présenté comme l'agent qui écrit le code, ce qui rend « sans écrire de code » cohérent ;
   - RAG développé, et rôle de chaque outil de la pile expliqué ;
   - « histoires utilisateur » remplacé par « récits utilisateur (*user stories*) » ;
   - lien vers la fiche du projet par son URL canonique ;
   - mention « © Anthony Hunt, tous droits réservés » (c'est déjà le régime par défaut, rien ne change juridiquement).
3. Audit : l'adresse de l'école, l'adresse du site et les identifiants Google Drive qu'il citait sont masqués.
4. Tests `tests/test_showcase.py` (9 tests, unittest + Pillow) :
   - même structure, même nombre d'images et de puces, mêmes chiffres dans les deux README ;
   - liens relatifs et images présents, textes alternatifs descriptifs ;
   - SVG valides, animations de moins de 1 Mo ;
   - aucune donnée privée (e-mail, IP, chemin local, clé d'API, lien Drive, nom exclu).

   Workflow `.github/workflows/checks.yml` : tests Python et vérification des liens par lychee (LinkedIn exclu, il répond 999 aux robots).
5. Ajout d'un `.gitignore` pour le bytecode Python.

## État de chaque critique de l'audit

Les numéros sont les lignes de `docs/audit-0212.md`.

| Ligne | Critique | État |
|---|---|---|
| 7 | README sans visuel | fait sur `revue-0212` (fusion de `refonte`) ; arrive sur `main` à la fusion, **à valider par Anthony** |
| 8 | Bonne version restée sur `refonte` | fait (fusionnée dans `revue-0212`) ; fusion dans `main` **à valider par Anthony** |
| 9 | Aucune démo consultable, pas de vidéo | partiellement : l'animation de démo est dans le README. Non fait pour la vidéo : rien d'hébergé publiquement à lier (les liens Drive ont été retirés exprès). **À valider par Anthony** : publier la vidéo de 1 min 31 sur ingevision.cloud/clips/ puis la lier |
| 10 | Topic `claude-code` injustifié | fait (Claude Code nommé dans la session 3) |
| 11 | Sigle GenAI4SC non développé | non fait : l'intitulé officiel n'est écrit nulle part dans le dépôt, je ne l'invente pas. **À valider par Anthony** |
| 12 | Liens et avertissement avant le titre | fait (titre et accroche en tête, auteur en pied de page, via `refonte`) |
| 13 | Jargon non expliqué | fait (RAG, ttyd/tmux, Traefik, embeddings, Groq, Apps Script expliqués ; MCP et « light pipeline » ne figurent plus dans le texte) |
| 14 | Section « What is public » redondante | fait (supprimée par `refonte`, la phrase est dans « Now » et le pied de page) |
| 15 | Topics incomplets | **à valider par Anthony** (voir les réglages proposés plus bas) |
| 16 | « Without writing code » contre agent de programmation | fait dans le README ; la description GitHub reste juste |
| 17 | Franglais dans README.fr.md | fait pour « histoires utilisateur ». *Supply chain*, *workflows* et *embeddings* sont gardés : ce sont les mots du métier |
| 18 | URL du site non canonique | fait dans les README ; champ homepage **à valider par Anthony** |
| 22 | Sondage gonflé, sans portée claire | fait (formulation exacte de `refonte` : « all agree … (55% strongly) », sondage de tout le cours) |
| 23 | Rôle ambigu | fait (3 sessions sur 9, deux en binôme, six données par d'autres). Le co-animateur n'est volontairement pas nommé (aucun nom de collègue) |
| 24 | Ni date ni établissement | date faite (« spring 2026, online ») ; l'établissement reste volontairement anonyme (règle : aucun nom de client) |
| 25 | Pas de schéma d'architecture | fait (`docs/architecture.svg` + version FR) |
| 26 | Aucune limite ni retour critique | partiellement : la ligne « Now » dit ce qui est arrêté. Les leçons tirées ne sont pas dans le dépôt et je ne les invente pas. **À valider par Anthony** : 2 ou 3 puces « What I would change » |
| 27 | Chiffres de matériel non montrés | fait en partie (la démo montre des workflows, une diapositive et le catalogue des équipes) |
| 28 | « groups » et « teams » confondus | fait (« sub-agents grouped into teams » contre « group terminals ») |
| 32 | `.claude/settings.json` (bypassPermissions) public | non fait : le fichier sert à configurer les sessions de revue sur cette branche. **À valider par Anthony** : ne pas le faire passer dans `main` (le retirer avant la fusion) et supprimer la branche après |
| 33 | Trois identités d'auteur dans l'historique | non fait : il faudrait réécrire l'historique de `main` (interdit). **À valider par Anthony** : garder une seule identité à l'avenir |
| 34 | Identifiants Drive dans l'historique | masqués dans l'audit. **À valider par Anthony** : restreindre le partage des deux fichiers dans Google Drive |
| 35 | Branches de travail publiques | **à valider par Anthony** : après la fusion, supprimer `refonte` et `revue-0212` |
| 36 | Message de commit en français | non fait (réécriture d'historique) ; tous les nouveaux commits sont en anglais |
| 37 | E-mail dans `.claude/settings.json` | même geste que la ligne 32 |
| 41 | Aucune CI | fait (workflow `checks`, vert) |
| 42 | Aucun extrait réutilisable | non fait : le matériel est privé, et je n'ai pas accès aux workflows. **À valider par Anthony** : publier un workflow d'exercice anonymisé en JSON |
| 46 | Aucune licence | fait (mention « all rights reserved »). Si tu préfères une licence ouverte (CC BY 4.0), c'est **à valider par Anthony** |
| 47 | Ni release ni tag | **à valider par Anthony** : tag `edition-2026` après la fusion |
| 48 | Aucun contact | fait en partie : le pied de page renvoie vers la fiche, LinkedIn et GitHub |
| 52 | og:image de la page = autre projet | **à valider par Anthony** (geste de production, voir plus bas) |
| 53 | `img/genai4sc.webp` inutilisée | non fait dans le README : c'est une bannière en français, et la démo est déjà en tête. À utiliser comme og:image (voir plus bas) |
| 54 | La page intègre le README de `main` | se règle à la fusion dans `main` ; **à valider par Anthony** |
| 55 | Rôle formulé différemment sur la page | fait côté README ; texte de la page **à valider par Anthony** |
| 59 | Comparaison avec des dépôts de cours réputés (tableau, témoignages) | non fait : pas de verbatim du sondage ni de répartition par session dans le dépôt, et je n'invente rien |
| 63 | Liens | fait : vérifiés automatiquement en CI à chaque push (sauf LinkedIn, à vérifier à la main) |

## Réglages GitHub proposés (non appliqués)

- Description : garder « Supply chain professionals build AI agents live, without writing code: the three agent sessions I prepared and taught in the GenAI4SC course. »
- Site (homepage) : `https://ingevision.cloud/en/?p=genai4sc`
- Topics : `ai-agents`, `multi-agent`, `rag`, `generative-ai`, `n8n`, `claude-code`, `supply-chain`, `course`, `education` (retirer `showcase`)
- Après relecture : fusionner `revue-0212` dans `main` sans `.claude/settings.json`, puis supprimer `refonte` et `revue-0212`, et créer le tag `edition-2026`.

## Gestes de production à valider

1. ingevision.cloud, fiche genai4sc :
   - remplacer l'og:image (aujourd'hui l'affiche de « La boucle ») par `https://ingevision.cloud/img/genai4sc.webp` ou une capture de `docs/demo.webp` ;
   - vérifier que la fiche reprend le README de `main` après la fusion ;
   - aligner la phrase sur le rôle (« 3 of the 9 sessions, two co-taught »).
2. Google Drive : restreindre le partage des deux vidéos dont les identifiants restent dans l'historique de `refonte`.
3. Si tu veux une démo vidéo : déposer la vidéo de 1 min 31 dans `ingevision.cloud/clips/` et me demander le lien à ajouter sous l'animation.
