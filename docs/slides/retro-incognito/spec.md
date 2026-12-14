# Spec — Rétrospective Incognito

## Public

Ingénieur(e)s data et IA. Connaissent le NER, les LLM, precision / recall / F1, les prompts ; ne connaissent pas le projet Incognito. On attend d'eux qu'ils repartent avec des pratiques réutilisables sur leurs propres projets LLM.

## Message clé

Un LLM apporte du jugement, pas de l'autonomie.

## Objectif

Rétrospective technique, nature pédagogique : faire comprendre où un LLM local apporte de la valeur dans un pipeline d'anonymisation, pourquoi il ne peut pas travailler seul, et ce que les utilisateurs attendent en plus. Structure en pyramide de Minto (réponse d'abord, trois leçons, preuves, annexes pour les questions).

## Format

- Contexte : présentation orale, 20 min + 5 min de questions. Le discours va dans les notes de l'orateur.
- Environ 18 slides principales + 3 slides d'annexe après la clôture.
- Registre : pitch (peu de texte, messages forts, gros chiffres, une idée par slide), avec des schémas dessinés là où il y a un mécanisme.
- Slides signature : couverture, ouverture (réponse), synthèse (manifeste).

## Matière

- `docs/retrospective_deck_prep.md` : notes finales, gouvernant, trois leçons, conclusion, annexes.
- `docs/pipeline_comparison/README.md` et `pipeline_comparison.json` : comparaison A (Gemma seul) / B (regex + GLiNER) / C (regex + GLiNER + Gemma), 3 runs Gemma, 14/12/2026.
- Code : `src/incognito/core/config.py` (prompt de Gemma, labels GLiNER), `src/incognito/api/routes.py` (revue : lister, ignorer, caviarder), `src/incognito/pipeline/keyfile.py` (mode réversible).
- Corpus : 2 PDF synthétiques anglais (7 pages, 35 données personnelles).

## Contraintes

- Langue : français, franglais assumé pour les termes du métier (precision, recall, F1, prompt, regex, NER, faux positif).
- Images : mix — bibliothèque OCTO (pictos), capture générée d'un PDF de test caviardé par l'app, emplacements « Image à insérer » pour le Word cassé et l'écran de revue.
- Couverture : titre + date du jour (14.12.26), sans événement.

## Maquette et variantes

Aucune.

## Faits à confirmer

| Fait | Source | Affiché ? |
|---|---|---|
| Les utilisateurs ont rejeté la sortie Word à cause de la mise en page | notes, souvenir de l'autrice | oui (slide 14) |
| Gemma rejette « Hearing Officer » en particulier (exemple de la slide 6) | README comparaison : 3 à 5 des 6 intitulés retirés, sans le détail par terme | oui (slide 6) |
| Tous les chiffres de la comparaison dépendent d'un changement non commité de `extractor.py` | git status | non (dit à l'oral, annexe) |
| OpenAI Privacy Filter gère le français | non vérifié | non (perspective dite à l'oral) |
| Le ministre de la Santé a annoncé la publication de tous les rapports d'évaluation des EHPAD | retour de l'autrice ; non trouvé tel quel (trouvé : l'ARS Île-de-France publie tous ses rapports de contrôle ; résultats du plan de contrôle rendus publics le 27/03/2025 par la ministre chargée de l'Autonomie) | oui (slide 3, « [source à compléter] ») |

## Questions ouvertes

Aucune : le cadrage a tout tranché.
