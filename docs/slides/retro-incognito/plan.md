# Plan — Rétrospective Incognito

Spec : `spec.md` — message clé : « Un LLM apporte du jugement, pas de l'autonomie. »

## Fil du deck

Situation (le besoin de l'agent administratif) → complication (Gemma seul rate la moitié des données, en 15 min) → question → réponse « jugement, pas autonomie » → trois leçons : ce que le LLM apporte et ce qu'il coûte (le « oui, mais » : la nuance contre le déterminisme), comment compenser ce prix côté technique, pourquoi pas seul côté utilisateurs → synthèse → chiffre à retenir et perspectives → questions, annexes.

| Partie | Idées-clés (une par slide) | Lien avec la suivante |
|---|---|---|
| 1. Introduction | deux besoins, une contrainte ; seul, le LLM rate la moitié ; la réponse ; trois leçons | annonce |
| 2. Le jugement et son prix | NER = forme, entraînement ; LLM = contexte, prompt et few-shot ; Gemma retire les intitulés de poste ; écrire la règle une fois ; le prix : ni constant, ni bien formaté, ni précis sur les positions | « donc » : ne lui confier que le jugement |
| 3. Pas seul (technique) | le plus petit travail ; même modèle 0,73 → 0,88, 10 min → 1 min ; un verdict, pas une position | « et » : pas seul non plus pour l'utilisateur |
| 4. Pas seul (usage) | garder son document, garder la main ; l'original revient, l'oubli ne se corrige pas ; la revue comme évaluation | conséquence |
| 5. Conclusion | synthèse ; chiffre et perspectives ; clôture | — |
| Annexes | corpus et méthode ; modèle anglais, pas de documents français ; pistes | — |

## Type de chaque slide

| # | Rôle | Structure du contenu | Schéma ? | Type retenu | Pourquoi | Écarté |
|---|---|---|---|---|---|---|
| 2 | situer | « utiliser l'IA **et** publier → une même contrainte » : convergence | oui | jonction 2 → 1 | les deux besoins se rejoignent visiblement | deux cartes : perdent la convergence |
| 3 | frapper | R2 « mais » R1 : une grandeur | non | chiffre héros + rappel de l'attente | « 1 sur 2 » se voit avant de se lire | tableau : trop tôt |
| 4 | accrocher | question puis réponse | non | message plein cadre (focus) | rupture, la réponse d'abord | — |
| 5 | structurer | « oui » / « pas seul » : 3 leçons groupées 1 + 2 | non (énumération groupée) | trois blocs emboîtés, accolades « Oui » et « Pas seul » | la pyramide se voit | sommaire à pastilles : cache le regroupement |
| 6 | expliquer | « le NER voit la forme, **alors que** le LLM juge » : opposition | non (face à face) | deux colonnes mêmes places, même exemple | la différence saute aux yeux | tableau de critères : abstrait |
| 7 | prouver | avant / après chiffré | non | barres comparées dessinées | grandeurs comparées | tableau : moins visible |
| 8 | décider | conflits relevés **donc** une règle **pour** prompt et labels | oui : fourche | artefact annoté + fourche 1 → 2 | le défaut concret puis la règle | liste de conseils |
| 9 | constater | trois faiblesses, chacune son chiffre | non | trois blocs emboîtés à chiffre géant | trois grandeurs indépendantes | schéma : décoratif |
| 10 | expliquer | regex **et** GLiNER → candidats → Gemma 1/0 → revue | oui | pipeline, preuves accrochées | le mécanisme est le message | colonnes de texte |
| 11 | prouver | trois configurations sur 4 critères | non | tableau, ligne C mise en avant | comparaison multi-critères | barres : 4 métriques de trop |
| 12 | montrer par l'exemple | la même demande au modèle, avant / après | non | bulles de dialogue V1 face à final | on voit la demande elle-même | puces |
| 13 | accrocher | un message | non | phrase-message plein cadre | rupture avant la partie usage | — |
| 14 | prouver | besoin 1 couvert, besoin 2 « mais » à moitié | non | deux moitiés avec captures et pastilles | preuve visuelle des deux besoins | texte |
| 15 | expliquer | « à chaque correction » : boucle | oui | cycle | itération = cycle | frise |
| 16 | conclure | le message clé + 3 pratiques | non | manifeste encadré d'une frise (S9) | synthèse signature | puces |
| 17 | chiffrer + ouvrir | 3 grandeurs + 2 pistes | non | bandeau de chiffres marine + deux blocs « Et ensuite » | mémorable, puis perspectives | — |
| 18 | conclure | clôture | non | layout 59 | — | — |
| A1–A3 | prouver / répondre | annexes | non | tableau ; deux blocs Q/R ; trois blocs pistes | lus seulement en Q&A | — |

## Plan de composition

| # | Titre-message | Focal | Contraste | Géométrie | Point de départ | Modèles consultés | Pictos | Matière |
|---|---|---|---|---|---|---|---|---|
| 1 | Couverture : « Incognito : anonymiser avec un LLM local » | titre | photo du layout | — | layout 40 | — | — | spec |
| 2 | Utiliser l'IA ou publier : il faut d'abord effacer les données personnelles | bloc contrainte | turquoise plein (cœur) | jonction 2 blocs → 1 bloc, picto portable | helpers (`join`) | exemple `dessins_ia_generative` (RAG) | bot-2, docksheets, ordinateur-portable | notes intro |
| 3 | Seul, un LLM local rate 4 données personnelles sur 10 | « 4 sur 10 » géant | échelle | bloc pâle « ce qu'on voulait » à gauche, chevron, chiffre héros + 2 petits chiffres | helpers (`kpi`) | — | chrono-2 | comparaison A |
| 4 | Un LLM local est-il utile pour anonymiser ? | la réponse | fond du focus | phrase centrée | layout 05 | — | — | notes |
| 5 | Le LLM juge bien, mais il ne peut pas travailler seul | les 3 leçons | une carte marine (leçon 1 = le oui) | 3 blocs emboîtés, accolades au-dessus | helpers (`bloc`, `medaillon`) | 41–49 (planche 04) | — | notes |
| 6 | Le NER voit la forme d'un nom, le LLM juge le contexte | verdict de Gemma | colonne droite à en-tête turquoise | deux colonnes, même extrait de texte, verdicts différents | helpers | 162 (avant/après) | — | config.py, README |
| 7 | Gemma retire les intitulés de poste, sans perdre un seul vrai nom | barres faux positifs 6 → 2,7 | barres turquoise (C) vs marine pâle (B) | 3 paires de barres dessinées | helpers (`_shape`, `rule`) | exemple `pedagogie` | — | JSON B, C |
| 8 | Écrire la règle une fois, pour le prompt et pour les labels | la règle (marine) | un aplat marine | relevé des conflits à gauche, fourche règle → prompt / labels à droite | helpers (`table`, `fork`) | 123 (tableau) | — | labels, config.py |
| 9 | Le prix : ni constant, ni bien formaté, ni précis sur les positions | 3 chiffres géants | échelle, blocs emboîtés | 3 colonnes `gap=0` | helpers (`bloc`, `kpi`) | 41 (planche 04) | — | README A |
| 10 | Donner au LLM le plus petit travail qui demande du jugement | boîte Gemma 1/0 | Gemma turquoise, conclusion marine | PDF → fourche regex / GLiNER → jonction candidats → Gemma → revue ; preuves accrochées dessous | helpers (`fork`, `join`, `connect`) | exemple `pipeline_preuves` | — | detector.py, README |
| 11 | Même modèle, plus petit travail : F1 0,73 → 0,88, 10 min → 1 min | ligne C | ligne turquoise, en-tête marine | tableau 4 × 6 | helpers (`table`) | 123–141 | — | README tableau |
| 12 | Demander au LLM un verdict, jamais une position dans le texte | réponse « 1 / 0 » | bulles, chevron | deux colonnes de bulles V1 > final, bandeau bas | helpers (`chat`, `banner`) | exemple `pedagogie` | chrono-1 | v1_detector.py, config.py |
| 13 | (message) Les utilisateurs veulent garder leur document et garder la main | la phrase | échelle, point turquoise | phrase géante, deux pictos | helpers (`statement`) | — | doc-word, usbilite | notes |
| 14 | L'original revient, mais un nom oublié ne se corrige pas | les deux captures | goutte image + pastilles ✓/✗ | deux moitiés emboîtées | helpers (`image_slot`, `photo`) | 41 | — | routes.py, keyfile.py |
| 15 | Faire de la revue humaine une évaluation, sans qu'aucune donnée ne sorte | « Évaluation » au cœur | turquoise plein au centre | cycle 4 étapes | helpers (`cycle`) | exemple `schemas_types` | — | notes leçon 3 |
| 16 | Un LLM apporte du jugement, pas de l'autonomie. | la phrase | frise de pictos reliés | manifeste encadré (S9) | helpers (`frise`) | `signature_corporate` 8 | intelligence-artificielle, cadenas-close, cycle, usbilite | notes conclusion |
| 17 | Même LLM, plus petit travail | 3 chiffres | bandeau marine | bandeau haut 3 kpis, deux blocs « Et ensuite » | helpers (`band`, `kpi`, `bloc`) | — | — | README, notes perspectives |
| 18 | Clôture | — | layout | — | layout 59 | — | — | — |
| A1 | Annexe — 2 documents, 35 données : des résultats indicatifs | tableau | en-tête marine | méthode à gauche, tableau par type à droite | helpers (`table`) | 123 | — | README |
| A2 | Annexe — Un modèle anglais, pas de documents français : ce qu'on sait | deux réponses | blocs | deux blocs Q/R + sources | helpers | — | — | notes annexes |
| A3 | Annexe — Trois pistes pour la suite | trois blocs | une carte turquoise (Privacy Filter) | trois colonnes emboîtées | helpers | 41 | — | notes perspectives |

## Vérifications du plan

- [x] Chaque slide a un rôle et un type, avec son pourquoi et l'alternative écartée.
- [x] Titres-messages, 70 caractères au plus.
- [x] Schémas seulement pour les mécanismes (2, 8, 10, 15).
- [x] Le message clé est porté par la 4 et la 16.
- [x] Les titres lus à la suite racontent le deck.
- [x] Chaque chiffre vient du README de comparaison ou des notes ; mêmes périmètres partout (corpus de 2 documents).
- [x] Images : pictos OCTO, capture générée, deux emplacements.
- [x] Signature : couverture, 4 (focus), 16 (manifeste).

## Décisions

- Retours 14/12 : la leçon 1 devient « la nuance contre le déterminisme ». La slide 9 (faiblesses du LLM seul) passe dans la leçon 1 comme « le prix », la lenteur part dans la leçon 2 (slide 11). Chiffres de Gemma seul alignés sur `pipeline_comparison.json` (F1 réparé 0,73, recall 0,62, ~10 min).

- Claim et preuve de la leçon 3 gardées séparées (13 message, 14 preuve) pour créer une rupture avant la dernière partie.
- Annexes après la clôture, pour les questions.
- Retours v1 : intercalaires de partie (layout 50) avec un titre en phrase avant chaque partie, et fil d'Ariane « Rétro Incognito | partie » sur chaque slide de contenu, pour savoir où l'on est dans le deck.
- Retours v1 : slide 2 refaite en deux besoins illustrés (logo ChatGPT, domaine public, Wikimedia Commons ; emplacement pour une capture du JT de TF1, aucune image libre trouvée) qui convergent vers la contrainte.
- Slide « Pas seul non plus du côté des utilisateurs » renommée « Ce que les utilisateurs attendent vraiment » pour ne pas répéter l'intercalaire.
