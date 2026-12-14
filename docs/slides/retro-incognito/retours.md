# Retours : retro-incognito

> [!info]- Mode d'emploi : trois gestes, et ce qui convient reste tel quel
> **1. Corriger un texte** : réécrivez-le après les deux-points, sans toucher au repère.
> `- [1.9] Texte : Sans données désensibilisées, aucune expérimentation.`
> devient `- [1.9] Texte : Sans données anonymisées, aucune expérimentation possible.`
>
> **2. Confier une consigne à l'agent** : une ligne `→` sous l'élément.
> `- [1.12] Texte : Dans vos standards technologiques…`
> `  → précise que l'environnement servira aussi aux devs de la DSI`
>
> **3. Remarque de design** : une puce sous « Design », avec un repère ou une position.
> `- [1.20] pastille trop voyante, plutôt une info discrète`
> `- bandeau du bas : élargir les cas d'usage`
>
> Notations : `/` retour à la ligne · `**gras**` · `==mot-clé==` (couleur d'accent, sur fond foncé) · `→ Claude :` notes de l'agent, à garder ou effacer.

## Tout le deck
-


## Slide 1 · Incognito : anonymiser avec un LLM local.
![](render/slide_01.png)

### Texte
- [1.1] Titre : Incognito : anonymiser avec un LLM local==.==
- [1.2] Titre : 14.12.26
- [1.3] Titre : Data & IA
- [1.4] Sous-titre : Rétrospective d'un pipeline d'anonymisation

### Design
-

### Remarques
-

## Slide 2 · Introduction : anonymiser sans rien laisser sortir
![](render/slide_02.png)

### Texte
- [2.1] Titre : Introduction : anonymiser sans rien laisser sortir
- [2.2] Sous-titre : 01

### Design
-

### Remarques
-

## Slide 3 · Utiliser l'IA ou publier : il faut d'abord effacer les données personnelles
![](render/slide_03.png)

### Texte
- [3.1] Titre : Utiliser l'IA ou publier : il faut d'abord effacer les données personnelles
- [3.2] Sous-titre : Deux besoins d'un agent administratif, une même contrainte.
- [3.3] Texte : Introduction
- [3.4] Texte : Rétro Incognito
- [3.5] Texte : Utiliser ChatGPT / sur ses documents de travail, pour écrire plus vite ses rapports. Impossible tant qu'ils contiennent des données personnelles.

- [3.6] Titre de bloc : Image à insérer / JT de TF1 : l'annonce

- [3.7] Texte : Publier les rapports d'EHPAD / Le ministre de la Santé a annoncé que tous les rapports d'évaluation des EHPAD seront rendus publics. [source à compléter]
- [3.8] Texte : **Retirer d'abord les données personnelles** : noms, adresses, téléphones, emails, sans que le document quitte l'organisation.
- [3.9] Texte : Logo ChatGPT : OpenAI, domaine public (Wikimedia Commons).

### Design
-

### Remarques
-

## Slide 4 · Seul, un LLM local rate la moitié des données personnelles
![](render/slide_04.png)

### Texte
- [4.1] Titre : Seul, un LLM local rate la moitié des données personnelles
- [4.2] Sous-titre : Gemma 4 E4B utilisé comme détecteur, sur 2 documents de test (7 pages, 35 données).
- [4.3] Texte : Introduction
- [4.4] Texte : Rétro Incognito

- [4.5] Titre de bloc : Ce qu'on voulait
- [4.6] Texte : La qualité d'un ChatGPT, sur un portable, sans cloud.

- [4.7] Texte : 1 sur 2
- [4.8] Texte : données personnelles ratées / (recall 0,56)
- [4.9] Texte : 12–20 min / pour 7 pages
- [4.10] Texte : F1 0,06 / tel que l'app l'utilisait (0,69 en réparant)

### Design
-

### Remarques
-

## Slide 5 · Un LLM local est-il utile pour anonymiser ?
![](render/slide_05.png)

### Texte
- [5.1] Titre : Un LLM local est-il utile pour anonymiser ?
- [5.2] Texte : Oui : un LLM apporte du jugement, / pas de l'autonomie==.==

### Design
-

### Remarques
-

## Slide 6 · Le LLM juge bien, mais il ne peut pas travailler seul
![](render/slide_06.png)

### Texte
- [6.1] Titre : Le LLM juge bien, mais il ne peut pas travailler seul
- [6.2] Sous-titre : Trois leçons : la première dit oui, les deux suivantes disent pas seul.
- [6.3] Texte : Introduction
- [6.4] Texte : Rétro Incognito
- [6.5] Texte : Oui
- [6.6] Texte : Pas seul

- [6.7] Titre de bloc : Le jugement
- [6.8] Texte : Le NER voit la forme d'un nom ; le LLM juge si c'est une donnée personnelle.

- [6.9] Titre de bloc : La technique
- [6.10] Texte : Trop lent, variable et fragile pour tout faire : ne lui confier que le jugement.

- [6.11] Titre de bloc : Les utilisateurs
- [6.12] Texte : Garder leur document, garder la main : la revue humaine peut devenir l'évaluation.

### Design
-

### Remarques
-

## Slide 7 · Leçon 1 : le LLM apporte du jugement
![](render/slide_07.png)

### Texte
- [7.1] Titre : Leçon 1 : le LLM apporte du jugement
- [7.2] Sous-titre : 02

### Design
-

### Remarques
-

## Slide 8 · Le NER voit la forme d'un nom, le LLM juge le contexte
![](render/slide_08.png)

### Texte
- [8.1] Titre : Le NER voit la forme d'un nom, le LLM juge le contexte
- [8.2] Sous-titre : Le même extrait du document de test, lu par GLiNER puis par Gemma.
- [8.3] Texte : Leçon 1 · Le jugement
- [8.4] Texte : Rétro Incognito

- [8.5] Titre de bloc : « …addressed to the **Hearing Officer**… approved by **Mrs. Penelope R. Hartwell-Whitfield**, Regional Director »

- [8.6] Titre de bloc : GLiNER, NER classique

- [8.7] Titre de bloc : « Hearing Officer » / personne : faux

- [8.8] Titre de bloc : « Penelope R. Hartwell-Whitfield » / personne : juste

- [8.9] Titre de bloc : **Il reconnaît une forme** : majuscules, titre, position dans la phrase.

- [8.10] Titre de bloc : Gemma, LLM

- [8.11] Titre de bloc : « Hearing Officer » / 0 : un intitulé de poste

- [8.12] Titre de bloc : « Penelope R. Hartwell-Whitfield » / 1 : une personne

- [8.13] Titre de bloc : **Il applique la règle du prompt** : « les intitulés de poste ne sont pas des données personnelles ».

### Design
-

### Remarques
-

## Slide 9 · Gemma retire les intitulés de poste, sans perdre un seul vrai nom
![](render/slide_09.png)

### Texte
- [9.1] Titre : Gemma retire les intitulés de poste, sans perdre un seul vrai nom
- [9.2] Sous-titre : Détection des personnes, sans Gemma puis avec Gemma : moyenne de 3 runs.
- [9.3] Texte : Leçon 1 · Le jugement
- [9.4] Texte : Rétro Incognito
- [9.5] Texte : Sans Gemma (regex + GLiNER)
- [9.6] Texte : Avec Gemma (pipeline actuel)
- [9.7] Texte : 2,7
- [9.8] Texte : Faux positifs
- [9.9] Texte : 0,70
- [9.10] Texte : 0,84
- [9.11] Texte : Precision
- [9.12] Texte : 0,93
- [9.13] Texte : 0,93
- [9.14] Texte : Recall
- [9.15] Texte : 2 documents synthétiques anglais, 15 personnes : une détection fait bouger la precision d'environ 6 points. Des résultats indicatifs.

### Design
-

### Remarques
-

## Slide 10 · Écrire la règle une fois, pour le prompt et pour les labels
![](render/slide_10.png)

### Texte
- [10.1] Titre : Écrire la règle une fois, pour le prompt et pour les labels
- [10.2] Sous-titre : Aujourd'hui, le prompt de Gemma et les labels de test ne disent pas la même chose.
- [10.3] Texte : Leçon 1 · Le jugement
- [10.4] Texte : Rétro Incognito
- [10.5] Texte : Trois adresses institutionnelles, trois traitements différents ; une adresse personnelle oubliée.
- [10.6] Texte : Une règle écrite / quoi, sur qui, dans quel contexte
- [10.7] Texte : Le prompt / de Gemma
- [10.8] Texte : Le guide / d'annotation

### Design
-

### Remarques
-

## Slide 11 · Leçon 2 : techniquement, il ne peut pas être seul
![](render/slide_11.png)

### Texte
- [11.1] Titre : Leçon 2 : techniquement, il ne peut pas être seul
- [11.2] Sous-titre : 03

### Design
-

### Remarques
-

## Slide 12 · Trop fragile, trop lent, trop variable pour travailler seul
![](render/slide_12.png)

### Texte
- [12.1] Titre : Trop fragile, trop lent, trop variable pour travailler seul
- [12.2] Sous-titre : Gemma 4 E4B utilisé seul comme détecteur, sur les 7 pages de test.
- [12.3] Texte : Leçon 2 · La technique
- [12.4] Texte : Rétro Incognito

- [12.5] Titre de bloc : 1 sur 20
- [12.6] Texte : **Fragile.** 1 position juste sur ~20 détections ; 8 % de JSON invalides.

- [12.7] Titre de bloc : 15 min
- [12.8] Texte : **Lent.** 12 à 20 minutes et 200 appels pour 7 pages. Regex + GLiNER : 24 secondes.

- [12.9] Titre de bloc : 0,68–0,70
- [12.10] Texte : **Variable.** Le F1 change d'un run à l'autre, même à température 0 et seed fixe.

- [12.11] Texte : Ce qu'il fait bien : quand il signale une donnée, il a presque toujours raison (precision 0,91).

### Design
-

### Remarques
-

## Slide 13 · Donner au LLM le plus petit travail qui demande du jugement
![](render/slide_13.png)

### Texte
- [13.1] Titre : Donner au LLM le plus petit travail qui demande du jugement
- [13.2] Sous-titre : Les outils déterministes trouvent, Gemma tranche par 1 ou 0, l'humain valide.
- [13.3] Texte : Leçon 2 · La technique
- [13.4] Texte : Rétro Incognito
- [13.5] Texte : PDF
- [13.6] Texte : Regex / téléphones, emails
- [13.7] Texte : GLiNER / noms, adresses
- [13.8] Texte : Candidats
- [13.9] Texte : Gemma : 1 ou 0 / noms seulement
- [13.10] Texte : Revue humaine

- [13.11] Titre de bloc : **24 s, recall 0,97.** Regex exact sur téléphones et emails.

- [13.12] Titre de bloc : **19 appels au lieu de 200.** Il lit le bloc de texte et la liste des candidats.

- [13.13] Titre de bloc : **Gemma en échec :** on garde le caviardage.

- [13.14] Titre de bloc : **Gemma n'ajoute rien : il retire des faux positifs.** La precision monte, pas le recall.

### Design
-

### Remarques
-

## Slide 14 · Même modèle, plus petit travail : F1 0,69 → 0,88, 15 min → 1 min
![](render/slide_14.png)

### Texte
- [14.1] Titre : Même modèle, plus petit travail : F1 0,69 → 0,88, 15 min → 1 min
- [14.2] Sous-titre : Trois configurations sur les mêmes 2 documents (7 pages, 35 données).
- [14.3] Texte : Leçon 2 · La technique
- [14.4] Texte : Rétro Incognito
- [14.5] Texte : Moyenne de 3 runs Gemma, température 0, seed 42. Résultats indicatifs : 35 données au total.

### Design
-

### Remarques
-

## Slide 15 · Demander au LLM un verdict, jamais une position dans le texte
![](render/slide_15.png)

### Texte
- [15.1] Titre : Demander au LLM un verdict, jamais une position dans le texte
- [15.2] Sous-titre : La même tâche, posée à Gemma dans la V1 puis dans le pipeline actuel.
- [15.3] Texte : Leçon 2 · La technique
- [15.4] Texte : Rétro Incognito
- [15.5] Texte : V1 : Gemma détecte
- [15.6] Texte : Actuel : Gemma juge
- [15.7] Texte : **Vous** : Extrais toutes les données personnelles de ce texte. Renvoie un JSON avec, pour chacune, le texte et ses positions de début et de fin.
- [15.8] Texte : **Le modèle** : [{"text": "Mr. James R. Calloway", "start": 212, "end": 233}, …] / positions fausses, JSON parfois invalide
- [15.9] Texte : **Vous** : Texte : « Sincerely, Eleanor S. Reinholt, Claims Authorization Specialist » / Candidats : 1. « Eleanor S. Reinholt »  2. « Claims Authorization Specialist »
- [15.10] Texte : **Le modèle** : 1: 1 / 2: 0
- [15.11] Texte : Exemples illustratifs, d'après les prompts réels de la V1 et du pipeline actuel.

- [15.12] Titre de bloc : **Et mesurer le LLM seul d'abord** : sa place dans le pipeline vient des données, pas de l'intuition.

### Design
-

### Remarques
-

## Slide 16 · Leçon 3 : les utilisateurs veulent garder la main
![](render/slide_16.png)

### Texte
- [16.1] Titre : Leçon 3 : les utilisateurs veulent garder la main
- [16.2] Sous-titre : 04

### Design
-

### Remarques
-

## Slide 17 · Ce que les utilisateurs attendent vraiment
![](render/slide_17.png)

### Texte
- [17.1] Titre : Ce que les utilisateurs attendent vraiment
- [17.2] Texte : Leçon 3 · Les utilisateurs
- [17.3] Texte : Rétro Incognito
- [17.4] Texte : Les utilisateurs veulent garder leur document et garder la main==.==
- [17.5] Texte : Continuer à travailler / sur leur document
- [17.6] Texte : Décider eux-mêmes / de ce qui est caviardé

### Design
-

### Remarques
-

## Slide 18 · L'original revient, mais un nom oublié ne se corrige pas
![](render/slide_18.png)

### Texte
- [18.1] Titre : L'original revient, mais un nom oublié ne se corrige pas
- [18.2] Sous-titre : Le premier besoin est couvert, le second à moitié.
- [18.3] Texte : Leçon 3 · Les utilisateurs
- [18.4] Texte : Rétro Incognito

- [18.5] Titre de bloc : Garder son document

- [18.6] Titre de bloc : Image à insérer / Word d'origine, mise en page cassée

- [18.7] Texte : **Word abandonné pour PDF** : la mise en page cassée faisait rejeter le document. **Mode réversible** : un mot de passe restitue l'original.

- [18.8] Titre de bloc : Garder la main

- [18.9] Titre de bloc : Image à insérer / Écran de revue d'Incognito

- [18.10] Étiquette : Ignorer un faux positif : possible
- [18.11] Étiquette : Ajouter une donnée oubliée : impossible
- [18.12] Texte : Ex. : « Thomas R. Calderón », raté dans un tableau.

### Design
-

### Remarques
-

## Slide 19 · Faire de la revue humaine une évaluation, sans sortir de données
![](render/slide_19.png)

### Texte
- [19.1] Titre : Faire de la revue humaine une évaluation, sans sortir de données
- [19.2] Sous-titre : Pas encore construit : c'est ce que nous ferions ensuite.
- [19.3] Texte : Leçon 3 · Les utilisateurs
- [19.4] Texte : Rétro Incognito
- [19.5] Texte : L'utilisateur revoit
- [19.6] Texte : Il ignore ou ajoute
- [19.7] Texte : Compteurs locaux
- [19.8] Texte : Pipeline réglé
- [19.9] Texte : Une évaluation / sur de vrais documents français

- [19.10] Titre de bloc : **Ajouter un oubli,** pas seulement ignorer un faux positif.

- [19.11] Titre de bloc : **Compter, pas copier :** des chiffres par type et par document, aucun contenu.

- [19.12] Titre de bloc : **Pas gratuit :** cela coûte le temps de revue de l'utilisateur.

### Design
-

### Remarques
-

## Slide 20 · Conclusion : du jugement, pas de l'autonomie
![](render/slide_20.png)

### Texte
- [20.1] Titre : Conclusion : du jugement, pas de l'autonomie
- [20.2] Sous-titre : 05

### Design
-

### Remarques
-

## Slide 21 · Un LLM apporte du jugement,
pas de l'autonomie.
![](render/slide_21.png)

### Texte
- [21.1] Titre : Un LLM apporte du jugement, / pas de l'autonomie==.==
- [21.2] Texte : Conclusion
- [21.3] Texte : Rétro Incognito
- [21.4] Texte : **Mettre le LLM là où il faut du jugement**, et écrire la règle une fois, pour le prompt et les labels. / **Ne jamais lui donner tout le travail** : les outils trouvent, le LLM juge, on le mesure seul d'abord. / **Faire de la revue humaine une évaluation** : chaque correction est un label qu'on n'a pas à créer.

### Design
-

### Remarques
-

## Slide 22 · À retenir : même LLM, plus petit travail
![](render/slide_22.png)

### Texte
- [22.1] Titre : À retenir : même LLM, plus petit travail
- [22.2] Texte : Conclusion
- [22.3] Texte : Rétro Incognito

- [22.4] Titre de bloc : ==15 → 1 min== / pour 7 pages
- [22.5] Texte : ==0,69 → 0,88== / de F1
- [22.6] Texte : ==200 → 19== / appels à Gemma

- [22.7] Texte : Et ensuite

- [22.8] Titre de bloc : Un modèle dédié pour trouver
- [22.9] Texte : OpenAI Privacy Filter, open-weight, étiquette directement le texte ; Gemma gardé pour juger.

- [22.10] Titre de bloc : GLiNER fine-tuné en français
- [22.11] Texte : entraîné et évalué avec les corrections de l'écran de revue.

### Design
-

### Remarques
-

## Slide 23 · 
![](render/slide_23.png)

### Texte

### Design
-

### Remarques
-

## Slide 24 · 2 documents, 35 données : des résultats indicatifs
![](render/slide_24.png)

### Texte
- [24.1] Titre : 2 documents, 35 données : des résultats indicatifs
- [24.2] Sous-titre : Annexe : corpus, méthode et résultats par type de donnée.
- [24.3] Texte : Annexes
- [24.4] Texte : Rétro Incognito

- [24.5] Titre de bloc : Méthode
- [24.6] Texte : 2 PDF synthétiques anglais, 7 pages / 35 données : 15 personnes, 10 adresses, 5 téléphones, 5 emails / Correspondance : même page, même bloc, même type, 1 caractère commun / Gemma : 3 runs, température 0, seed 42 / Une détection : environ 6 points de precision sur les personnes

- [24.7] Texte : A : Gemma seul. B : regex + GLiNER. C : B avec Gemma. Chaque case : precision / recall / F1.

### Design
-

### Remarques
-

## Slide 25 · Un modèle anglais, pas de tests en français : ce qu'on sait
![](render/slide_25.png)

### Texte
- [25.1] Titre : Un modèle anglais, pas de tests en français : ce qu'on sait
- [25.2] Sous-titre : Annexe : les deux questions qu'on nous posera.
- [25.3] Texte : Annexes
- [25.4] Texte : Rétro Incognito

- [25.5] Titre de bloc : Pourquoi un GLiNER anglais sur des documents français ?
- [25.6] Texte : knowledgator/gliner-pii-large-v1.0 (base DeBERTa-v3, anglaise) a battu le GLiNER multilingue sur notre corpus anglais. La littérature : un modèle propre au français gagne peu (CamemBERT 89,1 contre 87,4 F1 pour mBERT) ; les données dans la langue cible comptent plus. Pas encore validé en français.

- [25.7] Titre de bloc : Pourquoi pas de documents de test français ?
- [25.8] Texte : La première évaluation portait sur 5 vrais documents d'EHPAD. Ils contiennent de vraies données personnelles et ne peuvent pas être partagés : l'évaluation partageable est passée sur 2 documents américains synthétiques. La revue comme évaluation (leçon 3) est notre réponse.

### Design
-

### Remarques
-

## Slide 26 · Trois pistes pour la suite, de la plus simple à la plus lourde
![](render/slide_26.png)

### Texte
- [26.1] Titre : Trois pistes pour la suite, de la plus simple à la plus lourde
- [26.2] Sous-titre : Annexe : ce qu'on essaierait ensuite.
- [26.3] Texte : Annexes
- [26.4] Texte : Rétro Incognito

- [26.5] Titre de bloc : Des labels leurres dans GLiNER
- [26.6] Texte : Ajouter « intitulé de poste » et « organisation », puis les écarter : « Hearing Officer » n'aurait plus à tomber dans « personne ». Petit changement.

- [26.7] Titre de bloc : OpenAI Privacy Filter
- [26.8] Texte : Open-weight, Apache 2.0 ; étiquette le texte directement, 8 catégories ; F1 0,96 annoncé sur PII-Masking-300k. Français à vérifier.

- [26.9] Titre de bloc : GLiNER fine-tuné en français
- [26.10] Texte : Comme GLiNER2-PII (4 910 textes synthétiques, 7 langues dont le français). La famille GLiNER2 évolue vite.

### Design
-

### Remarques
-
<!-- empreinte : 12fb31f900d9 ; deck : 9ed373cdd357 -->
