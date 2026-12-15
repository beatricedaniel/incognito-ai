# Incognito retrospective: deck content v2

Content of the deck, slide by slide, with the text to say aloud. Built on 15/12/2026 from `docs/retrospective_deck_prep.md` (notes) and `feedback-v2.md` (review of the v1 render). Where they disagree, the feedback wins.

## For the Claude session that updates the deck

**Conventions**
- **On slide**: the exact French text to display. Nothing else goes on the slide.
- **Visual**: layout and image instructions. Not displayed.
- **Say**: the text between `<` and `>` is what the speaker says aloud. Copy it into the speaker notes, without the chevrons. (In `retrospective_deck_prep.md`, `<>` means "open question". Not here.)
- **Notes only**: facts and sources to add at the end of the speaker notes, under a « Sources » line. Neither displayed nor spoken.

**How to apply**
1. This file is the reference for texts, order and numbers. It replaces the outline in `feedback-v2.md` section 5 and the content in `build.py`, which is only partly updated (commit `c5a0e84`).
2. Update `plan.md`, then `build.py`, rebuild, re-render `render/`, regenerate `retours.md`.
3. Look at every rendered slide before reporting.

**Rules for every slide**
- No subtitle, except on the cover.
- No source or footnote line at the bottom.
- No methodology details on slides (temperature, seed, number of runs). Speaker notes only.
- Only two diagrams: the pipeline (slide 12) and the small 3-step strip (slide 16).
- No decorative pictogram. An image only if it is relevant, otherwise none.
- Breadcrumb: « Rétro Incognito | [part] », with the part names given below.
- If an image is missing, remove its zone and rebalance the slide. Never leave an « Image à insérer » placeholder in the final version.

## Outline and timing

| # | Slide | Part (breadcrumb) | Time |
|---|---|---|---|
| 1 | Couverture | | 0:20 |
| 2 | Chapitre : Introduction | | 0:10 |
| 3 | Deux besoins | Introduction | 1:15 |
| 4 | Seul, un LLM local rate 4 données sur 10 | Introduction | 1:15 |
| 5 | La question | Introduction | 0:20 |
| 6 | Oui, mais pas tout seul | Introduction | 1:00 |
| 7 | Chapitre : Leçon 1 | | 0:10 |
| 8 | Entraînement contre prompt | Leçon 1 · La nuance | 2:30 |
| 9 | La preuve | Leçon 1 · La nuance | 1:15 |
| 10 | Le prix de la nuance | Leçon 1 · La nuance | 2:00 |
| 11 | Chapitre : Leçon 2 | | 0:10 |
| 12 | Le pipeline | Leçon 2 · LLM as a judge | 2:00 |
| 13 | Même modèle, plus petit travail | Leçon 2 · LLM as a judge | 1:30 |
| 14 | Chapitre : Leçon 3 | | 0:10 |
| 15 | La revue humaine | Leçon 3 · Human in the loop | 1:15 |
| 16 | Le mode réversible | Leçon 3 · Human in the loop | 1:30 |
| 17 | Chapitre : Conclusion | | 0:05 |
| 18 | Le dernier filtre | Conclusion | 1:15 |
| 19 | Et ensuite | Conclusion | 1:30 |
| 20 | Clôture | | 0:10 |
| 21–24 | Annexes, for the Q&A only | Annexes | |

Total: just under 20 min, then 5 min of questions. The spoken text alone is about 2,100 words, so 15 to 16 min at a normal pace: the rest is for pauses and for reading the diagram and the tables.

---

# Introduction

## Slide 1: Couverture

**On slide**
- Titre : Incognito : anonymiser avec un LLM local.
- Sous-titre : Rétrospective d'un pipeline d'anonymisation
- 14.12.26 | Data & IA

**Visual**: no change. Replace the date if the talk is on another day.

**Say**

<Bonjour à tous. Je vais vous parler d'Incognito, un outil qui anonymise des PDF directement sur un portable, sans rien envoyer dans le cloud. C'est une rétrospective : ce qui a marché, ce qui n'a pas marché, et ce que vous pouvez réutiliser dans vos propres projets LLM.>

## Slide 2: Chapitre

**On slide**
- 01
- Introduction : anonymiser sans rien laisser sortir

**Visual**: no change.

**Say**

<On commence par le besoin.>

## Slide 3: Deux besoins

**On slide**
- Titre : Utiliser l'IA ou publier : il faut d'abord anonymiser
- Bloc gauche : **Utiliser ChatGPT** sur ses documents de travail
- Bloc droit : **Publier** les rapports d'évaluation des EHPAD

**Visual**: two equal blocks side by side, each with a large image and its line of text.
- Left: ChatGPT logo, `images/chatgpt2.jpg`.
- Right: screenshot of Léa Salamé presenting the France 2 20h, `images/salame_jt20h.jpg` (to capture, see the assets list).
- No join diagram, no turquoise box, no logo credit, no minister quote.

**Say**

<Mettez-vous à la place d'un agent administratif. Il a deux besoins.

Le premier : utiliser ChatGPT pour travailler plus vite sur ses documents, par exemple pour rédiger un rapport. Sauf que ses documents sont remplis de noms, d'adresses, de téléphones.

Le second : publier. On demande de plus en plus de transparence, par exemple sur les rapports d'évaluation des EHPAD. Et là encore, ces rapports parlent de vraies personnes.

Deux besoins très différents, mais la même contrainte : il faut d'abord retirer les données personnelles. Et il faut le faire sans que le document quitte l'organisation. Envoyer un document dans le cloud pour l'anonymiser, ce serait créer le problème qu'on essaie de résoudre.

Donc il nous faut un outil qui tourne en local.>

**Notes only**
- Image : © France Télévisions. Logo ChatGPT : OpenAI, domaine public (Wikimedia Commons).
- Vérifié : le 27/03/2025, la ministre chargée de l'Autonomie et du Handicap a rendu publics les résultats du plan de contrôle des EHPAD ; l'ARS Île-de-France publie ses rapports de contrôle. Aucune annonce trouvée disant que tous les rapports d'évaluation seront publiés : ne pas l'affirmer.

## Slide 4: Le LLM seul

**On slide**
- Titre : Seul, un LLM local rate 4 données personnelles sur 10
- Chiffre héros : **4 sur 10** / données personnelles ratées
- Second chiffre : **~10 min** / pour 7 pages

**Visual**: two metrics only, the first one much larger. Remove the « F1 0,06 » KPI and the « Ce qu'on voulait » block. Optional meme: expectation vs reality.

**Say**

<Ce qu'on voulait, c'était la qualité d'un ChatGPT, mais sur un portable.

Alors on a fait le plus simple : prendre un LLM local, Gemma 4, dans sa version E4B, lui donner le texte, et lui demander de trouver toutes les données personnelles.

Le résultat : il en rate environ 4 sur 10. Et il met à peu près 10 minutes pour 7 pages.

Pour de l'anonymisation, c'est éliminatoire. Si 4 noms sur 10 restent dans le document, le document n'est pas anonymisé.

Et encore, je suis sympa avec lui : ce chiffre, c'est après avoir corrigé une partie de ses erreurs. J'y reviens dans quelques minutes.>

**Notes only**
- Gemma seul, positions réparées : precision 0,89, recall 0,62, F1 0,73, 9,3 à 10,4 min. Tel que l'app l'utilisait : F1 0,06.
- 2 documents synthétiques anglais, 7 pages, 35 données. 3 runs, température 0, seed 42, 14/12/2026.
- Source : `docs/pipeline_comparison/README.md`.

## Slide 5: La question

**On slide**
- Un LLM local est-il utile pour anonymiser ?

**Visual**: the standard white content frame with the breadcrumb, not the dark `d.focus` frame. Question large and centred (`d.statement`). No answer on this slide.

**Say**

<D'où la question de cette rétrospective : est-ce qu'un LLM local est vraiment utile pour anonymiser des documents ? Ou est-ce qu'on s'est trompé d'outil ?>

## Slide 6: Les trois leçons

**On slide**
- Titre : Oui, mais pas tout seul
- 1. **La nuance** : il juge en contexte, mais il n'est pas déterministe.
- 2. **LLM as a judge** : ne lui confier que le verdict, dans un pipeline bien conçu.
- 3. **Human still in the loop** : l'utilisateur relit, et garde son original.

**Visual**: three blocks. Bracket « Oui » above block 1, « Pas tout seul » above blocks 2 and 3.

**Say**

<La réponse, c'est oui, mais pas tout seul. Un LLM apporte du jugement, pas de l'autonomie.

J'en tire trois leçons.

La première, c'est le oui : le LLM apporte de la nuance. Il sait juger en contexte, ce qu'un modèle classique fait mal. Mais cette nuance a un prix : il n'est pas déterministe.

La deuxième, c'est comment on paie ce prix : on ne lui donne que le verdict à rendre, et on construit un vrai pipeline autour. Le LLM comme juge, pas comme détecteur.

Et la troisième : l'humain reste dans la boucle. C'est lui qui relit, et il garde son document d'origine.>

---

# Leçon 1

## Slide 7: Chapitre

**On slide**
- 02
- Leçon 1 : la nuance, et son prix

**Say**

<Première leçon : la nuance.>

## Slide 8: Entraînement contre prompt

**On slide**
- Titre : Le NER apprend sa règle à l'entraînement, le LLM la lit dans le prompt
- Extraits du document de test :
  - « …addressed to the **Hearing Officer**… »
  - « Issuing officer: **Mrs. Penelope R. Hartwell-Whitfield** »

| | GLiNER (NER) | Gemma (LLM) |
|---|---|---|
| Hearing Officer | personne ✗ | 0 : un poste ✓ |
| Penelope R. Hartwell-Whitfield | personne ✓ | 1 : une personne ✓ |
| Où est la règle ? | 2 labels : `person`, `address` | Dans le prompt (extrait ci-dessous) |
| Changer la règle | Annoter, réentraîner | Éditer une ligne |

Extrait du prompt, en police à chasse fixe :

```
NOT PII (answer 0):
- Job titles, professional roles

Text: "Saint Joseph Medical Center, 2614 Lakewood Boulevard…"
1. "Saint Joseph" [PERSON] → 0
```

**Visual**: two columns, same rows on both sides, Gemma's header in turquoise. The prompt excerpt is the key element of the right column: show it as a real code block. No pictogram. If the slide is too dense, drop the two lines of the few-shot example first. If the title does not fit on two lines, use « NER : règle apprise. LLM : règle écrite. »
The v1 extract (« …approved by Mrs. Penelope… ») was not verbatim: use the two extracts above, which are.

**Say**

<Anonymiser, ce n'est pas se demander « est-ce que ça ressemble à un nom ? ». C'est se demander « est-ce que c'est une donnée personnelle, sur une vraie personne ? ». Et ça, c'est une question de nuance.

Un exemple, tiré de notre document de test. « Hearing Officer », avec des majuscules, au milieu d'une phrase. GLiNER, notre modèle de NER, le classe comme une personne. Ça a la forme d'un nom, donc c'est un nom. Gemma, lui, répond zéro : c'est un poste, pas une personne.

Pourquoi cette différence ? Parce que la règle n'est pas au même endroit.

Dans un NER classique, spaCy, BERT, la notion de personne est apprise à l'entraînement. Si je veux lui expliquer qu'un intitulé de poste ne compte pas, je dois annoter des exemples, puis réentraîner. Et recommencer à chaque fois que la règle change. GLiNER est plus souple, il me laisse choisir mes catégories au lancement. Mais une catégorie, c'est juste un mot : « person ». Je ne peux pas lui dire « une personne, sauf si c'est un poste ».

Avec un LLM, la règle est écrite dans le prompt. Vous avez un extrait du nôtre à l'écran : les intitulés de poste, les organisations, les adresses d'administration ne sont pas des données personnelles. Et on ajoute deux exemples résolus. C'est du few-shot, tout simplement. Si la règle change, j'édite une ligne et je relance.

Pour être honnête, un NER entraîné sur nos propres exemples apprendrait aussi cette nuance. La vraie différence, c'est le coût de chaque changement. Et le fait que la règle, ici, tout le monde peut la lire.>

**Notes only**
- Prompt : `GEMMA_CONFIRM_SYSTEM`, `src/incognito/core/config.py`. Seuils GLiNER : 0,5 (personne), 0,3 (adresse), même fichier. GLiNER est utilisé tel quel, sans fine-tuning.

## Slide 9: La preuve

**On slide**
- Titre : Gemma retire au moins la moitié des faux noms, sans perdre un vrai nom
- Chiffre à part : **6 → 2 ou 3** / faux positifs sur les personnes
- Barres, sans Gemma puis avec Gemma :
  - Precision : 0,70 → 0,84
  - Recall : 0,93 → 0,93

**Visual**: bars for precision and recall only, on the same 0–1 scale. The false-positive count is a large number beside the chart, not a bar: a count and a ratio must not share an axis. Legend: « Sans Gemma (regex + GLiNER) », « Avec Gemma ».

**Say**

<Est-ce que ça se voit dans les chiffres ? Oui.

Ici, on regarde seulement la détection des personnes, sans Gemma, puis avec Gemma.

GLiNER seul fait 6 faux positifs. Avec Gemma derrière, il en reste 2 ou 3. Ceux qui disparaissent à chaque fois, ce sont des intitulés de poste : « Hearing Officer », « Senior HCV Caseworker ». Exactement ce que la règle du prompt lui demande d'écarter.

La precision passe de 0,70 à 0,84. Et le plus important, c'est la barre qui ne bouge pas : le recall. Gemma n'a rejeté aucun vrai nom.

Il n'est pas parfait pour autant : il laisse passer « Executive Director » à chaque run, alors que c'est aussi un poste. Et c'est un petit corpus, deux documents, quinze personnes. Donc prenez ça comme une tendance, pas comme un benchmark.>

**Notes only**
- Moyenne de 2,7 faux positifs sur 3 runs. F1 personnes : 0,80 → 0,88. Pipeline entier : precision 0,74 → 0,80, F1 0,84 → 0,88, recall 0,97.
- Retirés à chaque run : « Hearing Officer » (2 fois), « Senior HCV Caseworker ». « Head of Household » : retiré 1 run sur 3. Restent à chaque run : « Executive Director », « spouse ».
- Une détection fait bouger la precision d'environ 6 points.

## Slide 10: Le prix de la nuance

**On slide**
- Titre : Le prix de la nuance : rien n'est garanti
- **0,70 à 0,77** / le F1 change d'un run à l'autre
- **6,5 %** / de réponses en JSON invalide
- **1 sur 22** / position juste dans le texte

**Visual**: three large numbers, equal weight, nothing else. Optional meme: « Same prompt, different answer ». No pictogram, no takeaway banner.

**Say**

<Mais cette nuance a un prix. Un process d'anonymisation a besoin de garanties, et un LLM n'en donne pas. Ces trois chiffres, c'est Gemma utilisé seul, comme détecteur.

Un : il n'est pas constant. Même texte, même prompt, température à zéro, seed fixe. Et le F1 varie quand même de 0,70 à 0,77 selon le run. Un NER, lui, donne la même réponse à chaque fois.

Deux : le format casse. On lui demandait du JSON. Dans 6,5 % des cas, le JSON est invalide. Et un JSON invalide, ce sont des données personnelles qui ne seront pas masquées.

Trois, et c'est le plus parlant : les positions. Pour masquer un nom dans un PDF, je dois savoir exactement où il est, au caractère près. Sur environ 22 données correctement trouvées, une seule avait la bonne position. Une.

La raison est simple : un LLM lit des tokens, pas des caractères. On lui demande de compter des choses qu'il ne voit pas. Un NER, au contraire, rattache chaque token à sa place dans le texte. Les positions, il les a par construction.

C'est ça que j'avais corrigé tout à l'heure. Avec ses propres positions, le F1 de Gemma n'est pas de 0,73. Il est de 0,06.

Et pourtant, quand il signale quelque chose, il a raison presque 9 fois sur 10. Donc son jugement est bon. C'est tout le reste qui ne l'est pas. Comment on garde l'un sans dépendre de l'autre ?>

**Notes only**
- 20, 21 ou 24 détections justes selon le run (recall 0,57 à 0,69). JSON invalide : 11 à 14 blocs sur 200. Precision 0,89.
- Cause probable de la variabilité : requêtes parallèles regroupées sur le GPU. L'app elle-même ne fixe ni température ni seed.
- À dire si on demande : le prompt V1 parlait de « French text » sur un corpus anglais, et demandait des positions de caractères.

---

# Leçon 2

## Slide 11: Chapitre

**On slide**
- 03
- Leçon 2 : LLM as a judge, pas détecteur

**Say**

<C'est la deuxième leçon : le LLM comme juge, pas comme détecteur.>

## Slide 12: Le pipeline

**On slide**
- Titre : Les outils trouvent, Gemma tranche, l'humain valide
- Schéma : PDF → [**Regex** : téléphones, emails] + [**GLiNER** : noms, adresses] → Candidats → **Gemma : 1 ou 0** (noms seulement) → Revue humaine
- Preuve sous Regex : **10 sur 10** téléphones et emails
- Preuve sous GLiNER : **24 sur 25** noms et adresses
- Preuve sous Gemma : **19 appels** au lieu de 200
- Preuve sous Gemma, seconde ligne : en échec, on garde le caviardage
- Bandeau : **Gemma n'ajoute rien : il retire des faux positifs.**

**Visual**: the main diagram of the deck. Gemma in turquoise.
- Each proof must be linked to its own box. In v1 the Regex proof landed under GLiNER: give Regex and GLiNER one proof each, for example Regex proof above its box and GLiNER proof below.
- « 34 sur 35 » and « 20 s » are figures for Regex and GLiNER together: do not attach them to one box.

**Say**

<L'idée, c'est de donner au LLM le plus petit travail qui demande du jugement. Et de confier tout le reste à des outils fiables.

On lit de gauche à droite. On extrait le texte du PDF. Les regex cherchent les téléphones et les emails : c'est un format, pas besoin d'intelligence, et elles les trouvent tous. GLiNER cherche les noms et les adresses : il en trouve 24 sur 25. À eux deux, ils mettent 20 secondes, et ils donnent des positions exactes.

Ensuite seulement arrive Gemma. Il reçoit le texte et une liste numérotée de noms candidats. Pour chacun, il répond un ou zéro. C'est tout.

Reprenez les trois problèmes de tout à l'heure. Les positions ? Elles viennent des outils, plus de Gemma. Le format ? Un chiffre par ligne, difficile à casser. La constance ? Si Gemma change d'avis, il peut varier sur les faux positifs, mais il ne décide plus de tout.

Et un choix de sécurité important : si Gemma plante, ou s'il oublie un candidat, on garde le caviardage. Dans le doute, on masque.

Retenez la phrase du bas : Gemma n'ajoute rien. Il ne trouve aucun nom nouveau, il retire des erreurs.>

**Notes only**
- Regex 10/10 (5 téléphones, 5 emails). GLiNER 24/25 (14 personnes sur 15, 10 adresses sur 10). Ensemble 34/35, recall 0,97, 20 s.
- Lots de 10 candidats, 5 appels en parallèle. Code : `src/incognito/pipeline/detector.py`, `detect_ner.py`.
- Limite : en théorie, Gemma peut rejeter un vrai nom. Ce n'est arrivé dans aucun des 3 runs.
- Les adresses ne passent pas par Gemma : il reste 6 faux positifs d'adresses, dont 4 sont de simples mots comme « Address ».

## Slide 13: Même modèle, plus petit travail

**On slide**
- Titre : Même modèle, plus petit travail : F1 0,73 → 0,88, 10 min → 1 min

| Configuration | Precision | Recall | F1 | Temps | Appels Gemma |
|---|---|---|---|---|---|
| A. Gemma seul, tel quel | 1,00 | 0,03 | 0,06 | ~10 min | 200 |
| A. Gemma seul, positions réparées | 0,89 | 0,62 | 0,73 | ~10 min | 200 |
| B. Regex + GLiNER | 0,74 | 0,97 | 0,84 | 20 s | 0 |
| **C. Regex + GLiNER + Gemma** | **0,80** | **0,97** | **0,88** | **~1 min** | **19** |

**Visual**: table, row C highlighted in turquoise. Remove the empty turquoise row under the table (v1 defect). No footnote.

**Say**

<Voilà ce que ça donne.

En haut, Gemma tout seul : d'abord tel quel, puis avec les positions réparées. En bas, le pipeline actuel. C'est le même modèle, sur la même machine. On a juste changé son travail. Le F1 passe de 0,73 à 0,88. On passe de 10 minutes à une minute. Et de 200 appels à 19.

Mais regardez la ligne du milieu, la B, sans aucun LLM. Elle est déjà à 0,84, en 20 secondes. Donc soyons honnêtes : le plus gros du gain vient des regex et de GLiNER. Gemma ajoute les derniers points, sur la precision, sans rien perdre en recall.

C'est une petite contribution, mais c'est celle que les autres outils ne savent pas faire. Et elle coûte une quarantaine de secondes.

Le conseil que j'en tire pour vos projets : mesurez le LLM seul, et mesurez le pipeline sans LLM. C'est la seule façon de savoir ce qu'il vous apporte vraiment.>

**Notes only**
- B est environ 29 fois plus rapide que A. C : 53 à 84 s selon le run, médiane 54 s.
- Le corpus est petit (35 données) : résultats indicatifs.
- Ces chiffres incluent la correction de l'extracteur PDF (lignes jointes par un retour à la ligne, commit `bf32760`).

---

# Leçon 3

## Slide 14: Chapitre

**On slide**
- 04
- Leçon 3 : human still in the loop

**Say**

<Troisième leçon : même avec un bon pipeline, l'humain reste dans la boucle.>

## Slide 15: La revue humaine

**On slide**
- Titre : L'utilisateur peut retirer une erreur, pas encore ajouter un oubli
- ✓ Retirer un faux positif
- ✗ Ajouter une donnée oubliée
- Exemple : « Thomas R. Calderón », raté dans un tableau

**Visual**: the review screen as a large screenshot, `images/review_screen.png` (to capture), with the two ✓ / ✗ labels beside it.

**Say**

<0,97 de recall, c'est bien. Mais ça veut dire qu'on rate encore quelque chose. Donc avant de caviarder, l'utilisateur relit.

Voici l'écran de revue. Le document avec les détections surlignées, la liste sur le côté, et un avertissement clair : l'IA peut en oublier. Rien n'est caviardé tant que l'utilisateur n'a pas validé.

S'il voit un faux positif, il le retire en un clic. Mais s'il voit un oubli, il ne peut rien faire. Et ça, c'est notre erreur de conception.

Un cas concret : dans notre document de test, le conjoint, Thomas Calderón, apparaît dans un tableau. Le pipeline le rate à chaque fois. Un humain le verrait tout de suite, et il ne pourrait pas le corriger.

On a donné à l'utilisateur le pouvoir de corriger l'erreur la moins grave. Masquer un mot en trop, c'est gênant. Laisser passer un nom, c'est une fuite.>

**Notes only**
- Cause : GLiNER étiquette le mot « spouse » au lieu du nom. Seul oubli du pipeline sur 35 données.
- API actuelle : lister, ignorer, caviarder (`src/incognito/api/routes.py`). Avertissement affiché : « AI detection may miss some entities. »

## Slide 16: Le mode réversible

**On slide**
- Titre : Un mot de passe, et l'original revient
- Étapes : PDF caviardé → mot de passe → original
- Une ligne : **Un seul fichier, deux niveaux d'accès**

**Visual**: a 3-step strip with real screenshots.
- Left: `images/ssa_redacted_p1.png`. Right: `images/ssa_original_p1.png`. Both are in the repo.
- Middle: the recovery screen, `images/recover_screen.png` (to capture). Without it, a simple arrow labelled « mot de passe ».

**Say**

<L'autre chose que les utilisateurs nous ont apprise, c'est qu'un document anonymisé ne leur suffit pas. Ils veulent continuer à travailler sur leur document.

On avait d'abord essayé avec Word. Mais le caviardage cassait la mise en page, et les utilisateurs rejetaient le résultat avant même de regarder l'anonymisation.

On est donc passés au PDF, avec un mode réversible. Le fichier caviardé contient aussi l'original, chiffré. Si vous n'avez pas le mot de passe, c'est un PDF caviardé normal, et le texte masqué est vraiment supprimé : ce n'est pas un rectangle noir posé par-dessus. Si vous avez le mot de passe, vous récupérez votre original.

Un seul fichier, deux niveaux d'accès. On le partage avec un collègue, et seul celui qui a le mot de passe voit tout.

Et pour publier, on garde le mode irréversible, qui est le mode par défaut. On ne met pas en ligne un fichier qui contient l'original, même chiffré.>

**Notes only**
- Fichier `.pdfkey` : AES-256-GCM, clé dérivée du mot de passe par Argon2id (12 caractères minimum), original joint au PDF. Code : `src/incognito/pipeline/keyfile.py`, `recovery.py`, `POST /api/recover`.
- On récupère l'original, pas une version modifiée du document caviardé.
- Si on demande pourquoi les zones noires sont larges : le caviardage couvre le bloc de texte entier, pas seulement la donnée.

---

# Conclusion

## Slide 17: Chapitre

**On slide**
- 05
- Conclusion : du jugement, pas de l'autonomie

**Say**

<Je conclus.>

## Slide 18: Le dernier filtre

**On slide**
- Titre : Le LLM est le dernier filtre, pas le pipeline
- **Un oubli coûte cher** : les outils ratissent large, le LLM fait le tri.
- **Sans ingénierie en amont, il ne sert à rien** : extraction, regex, NER.
- **L'humain garde la main**, et son original.

**Visual**: text only, large, lots of white space. No pictogram frieze.

**Say**

<Si vous ne gardez qu'une idée : le LLM est le dernier filtre, pas le pipeline.

En anonymisation, un seul oubli peut coûter très cher. Donc on règle les outils pour ratisser large, quitte à attraper des choses en trop. Et c'est là que le LLM devient précieux : il fait le tri que personne d'autre ne sait faire, parce qu'il comprend qu'un poste n'est pas une personne. C'est un petit filtre, mais c'est lui qui rend le résultat utilisable.

Par contre, sans ingénierie en amont, ce filtre ne sert à rien. Il faut une extraction de PDF propre, des regex, un modèle de NER qui trouve les candidats. Un LLM ne peut pas juger ce qu'on ne lui a pas montré.

Et au bout de la chaîne, il reste un humain, qui relit, et qui garde son original.>

**Notes only**
- Attention à la formulation : Gemma réduit les faux positifs, il n'évite aucun oubli. Ne pas dire que le LLM protège contre les oublis.
- Le recall de 0,97 vient entièrement des regex et de GLiNER.

## Slide 19: Et ensuite

**On slide**
- Titre : Et ensuite : mieux trouver, et apprendre de la revue
- Bandeau de chiffres : **~10 → ~1 min** / pour 7 pages · **0,73 → 0,88** / de F1 · **200 → 19** / appels à Gemma
- 1. **Un modèle local spécialisé pour trouver** : OpenAI Privacy Filter. Gemma reste le juge.
- 2. **La revue humaine devient l'évaluation** : chaque correction est comptée, tout reste en local.

**Visual**: the two ideas are the focus, the KPI band is secondary. No pictogram. Do not mention the French fine-tuning of GLiNER here (it is in the annex).

**Say**

<Et la suite ? Deux pistes.

La première : remplacer l'outil qui trouve. OpenAI a publié Privacy Filter, un modèle ouvert, spécialisé dans les données personnelles, qui peut tourner en local. Il étiquette directement le texte : pas de JSON à casser, pas de positions à deviner. Il trouverait, et Gemma resterait le juge. Il reste à vérifier ce qu'il vaut en français.

La deuxième me tient plus à cœur : transformer la revue humaine en évaluation. Aujourd'hui, quand un utilisateur corrige une erreur, cette information est perdue. Demain, il pourrait aussi ajouter un oubli, et on compterait ces corrections. Seulement des chiffres, aucun contenu, et tout reste sur sa machine.

On aurait enfin une évaluation sur de vrais documents français, ceux qu'on n'a pas le droit de sortir. Et de quoi régler le pipeline sur des faits, pas sur des intuitions.

Ce n'est pas encore construit, et ce n'est pas gratuit : ça demande du temps de relecture aux utilisateurs.

Je vous laisse avec ces trois chiffres. Même LLM, plus petit travail : de 10 minutes à une, de 0,73 à 0,88 de F1, et de 200 appels à 19.>

**Notes only**
- Privacy Filter : avril 2026, Apache 2.0, 1,5 milliard de paramètres dont 50 millions actifs, 8 catégories, F1 de 0,96 annoncé sur PII-Masking-300k. Source : openai.com/index/introducing-openai-privacy-filter
- Support du français : à vérifier sur la model card avant le talk.
- Des compteurs permettent d'évaluer et de régler des seuils, pas de réentraîner un modèle : il faudrait pour ça garder le contenu des corrections.

## Slide 20: Clôture

**On slide**: closing layout, no change.

**Say**

<Merci. Je prends vos questions.>

---

# Annexes (Q&A only)

## Slide 21: Corpus, méthode et résultats par type

**On slide**
- Titre : 2 documents, 35 données : des résultats indicatifs
- Méthode :
  - 2 PDF synthétiques anglais, 7 pages
  - 35 données : 15 personnes, 10 adresses, 5 téléphones, 5 emails
  - Détection juste : même page, même bloc, même type, 1 caractère commun

| Precision / recall / F1 | Gemma seul, réparé | Regex + GLiNER | Regex + GLiNER + Gemma |
|---|---|---|---|
| Personne | 0,97 / 0,60 / 0,74 | 0,70 / 0,93 / 0,80 | 0,84 / 0,93 / 0,88 |
| Adresse | 0,71 / 0,50 / 0,59 | 0,63 / 1,00 / 0,77 | 0,63 / 1,00 / 0,77 |
| Téléphone | 0,93 / 0,67 / 0,75 | 1,00 / 1,00 / 1,00 | 1,00 / 1,00 / 1,00 |
| Email | 1,00 / 0,87 / 0,93 | 1,00 / 1,00 / 1,00 | 1,00 / 1,00 / 1,00 |

**Visual**: method on the left, table on the right, centred vertically. Remove the empty turquoise row. No temperature or seed on the slide.

**Say**

<Le corpus est petit : deux documents synthétiques en anglais, 35 données. Une seule détection fait bouger la precision des personnes d'environ 6 points. Les configurations avec Gemma ont tourné trois fois, à température zéro et seed fixe. Donc la tendance est claire, mais je ne défendrais pas la deuxième décimale.>

## Slide 22: Le français

**On slide**
- Titre : Un modèle anglais, pas de tests en français : ce qu'on sait
- **Pourquoi un GLiNER anglais ?** Il a battu le GLiNER multilingue sur notre corpus anglais. Pas encore validé en français.
- **Pourquoi pas de tests en français ?** Nos 5 vrais documents d'EHPAD contiennent des données personnelles : impossible de les partager.

**Visual**: two blocks, centred vertically.

**Say**

<Deux questions légitimes.

Pourquoi un modèle anglais ? Parce qu'il était meilleur que la version multilingue sur notre corpus, qui est en anglais. La littérature dit qu'un modèle de base propre au français apporte un gain limité, et que les données d'entraînement dans la langue cible comptent davantage. Mais honnêtement, on ne l'a pas encore validé en français.

Pourquoi pas de documents français ? La première évaluation portait sur cinq vrais documents d'EHPAD. On ne peut pas les partager, donc on est passés à des documents synthétiques. C'est exactement pour ça que je veux faire de la revue humaine une évaluation locale.>

**Notes only**
- Modèle : knowledgator/gliner-pii-large-v1.0 (base DeBERTa-v3 large). Comparé à urchade/gliner_multi-v2.1.
- CamemBERT 89,1 contre mBERT 87,4 de F1 en NER français : arxiv.org/abs/1911.03894. Étude NER multilingue 2026 : arxiv.org/abs/2601.06347.
- Commits `5975699` (documents réels) et `81b374e` (corpus synthétique).

## Slide 23: Trois pistes

**On slide**
- Titre : Trois pistes, de la plus simple à la plus lourde
- 1. **Des labels leurres dans GLiNER** : ajouter « intitulé de poste » et « organisation », puis les écarter.
- 2. **OpenAI Privacy Filter** : open-weight, 8 catégories, positions exactes. Français à vérifier.
- 3. **GLiNER fine-tuné en français** : sur des textes synthétiques.

**Visual**: three blocks, centred vertically.

**Say**

<La plus simple : donner à GLiNER d'autres catégories. Aujourd'hui, il ne connaît que « personne » et « adresse », donc « Hearing Officer » ne peut tomber que dans « personne ». Si on ajoute « intitulé de poste » et qu'on jette ensuite cette catégorie, une partie des erreurs pourrait disparaître avant même d'arriver à Gemma. On ne l'a pas encore testé.

Ensuite, Privacy Filter, dont j'ai parlé.

Et la plus lourde : fine-tuner GLiNER sur du français, avec des données synthétiques. C'est comme ça qu'ont été construites les versions récentes spécialisées dans les données personnelles.>

**Notes only**
- GLiNER2-PII : 4 910 textes synthétiques, 7 langues dont le français, arxiv.org/abs/2605.09973. GLiNER2 : arxiv.org/abs/2507.18546.
- Données synthétiques multilingues : huggingface.co/datasets/E3-JSI/synthetic-multi-pii-ner-v1

## Slide 24: Écrire la règle une fois

**On slide**
- Titre : Écrire la règle une fois, pour le prompt et pour les labels

| Dans le document | Labels de test | Règle du prompt |
|---|---|---|
| Bureau de l'office du logement | personnelle | institutionnelle |
| Bureau de la Social Security | non | institutionnelle |
| Adresse de l'hôpital (lieu de travail) | personnelle | institutionnelle |
| 5318 Bryant Avenue, page 4 | absente | personnelle |

**Visual**: the table alone, full width. No fork diagram, no footnote, no empty turquoise row.

**Say**

<Un piège qu'on a découvert en route : notre prompt et nos labels de test ne disent pas la même chose. Le prompt dit qu'une adresse d'administration n'est pas une donnée personnelle. Nos labels disent parfois oui, parfois non. Et une vraie adresse personnelle a été oubliée dans les labels, donc une bonne détection est comptée comme une erreur.

La prochaine fois, on écrit la règle une seule fois, avec les utilisateurs, et on s'en sert à la fois pour le prompt et pour le guide d'annotation.>

---

# Assets to capture

| File (in `images/`) | Slide | What to capture |
|---|---|---|
| `salame_jt20h.jpg` | 3 | Screenshot of Léa Salamé presenting the France 2 20h, from france.tv |
| `review_screen.png` | 15 | Incognito review screen: highlighted preview, detection list, dismiss button, disclaimer. Run `uv run incognito` with Ollama and `gemma4:e4b`, then upload `tests/evaluation/corpus/housing_allocation_decision_notice.pdf` (the document with « Thomas R. Calderón ») |
| `recover_screen.png` | 16 | Recovery screen with the passphrase field (optional) |

Already in the repo: `chatgpt2.jpg`, `ssa_original_p1.png`, `ssa_redacted_p1.png`.

# To confirm by the author

1. **Slide 4**: « 4 sur 10 » comes from the committed run. « 1 sur 2 » came from an earlier run and must not be mixed in.
2. **Slide 16**: the Word story (users rejected the output because of the layout) comes from memory. Adjust it if the facts differ.
3. **Slide 19**: check Privacy Filter's French support on its model card before the talk.
4. **Slides removed from the main deck**: « Écrire la règle une fois » is now annex 24, and the before/after prompt slide is merged into slide 12. Tell the session if you want them back.
