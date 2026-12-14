"""Deck « Rétrospective Incognito » (OCTO), généré depuis plan.md.

    uv run --with python-pptx --with pillow python docs/slides/retro-incognito/build.py
"""
import sys
from pathlib import Path

SKILL = Path.home() / ".claude/skills/octo-slides"
sys.path.insert(0, str(SKILL / "scripts"))
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402

from octo_slides import (CONTENT, NAVY, NAVY_5, NAVY_10, NAVY_20, NAVY_80, TURQ, TURQ_10, TURQ_20,  # noqa: E402
                         TURQ_30, WHITE, Deck, Frame, bloc_height, text_height)

HERE = Path(__file__).resolve().parent
IMG = HERE / "images"
d = Deck(target="gslides")
DECK = "Rétro Incognito"
SECTION = None


def slide(title, subtitle=None, **kw):
    """Slide de contenu + fil d'Ariane de la partie en cours (repère dans le deck)."""
    s = d.slide(title, subtitle, **kw)
    if SECTION:
        d.fil(s, DECK, SECTION)
    return s


def chapitre(titre, numero, visuel, notes):
    s = d.chapter(titre, numero, visual=visuel)
    d.notes(s, notes)

# ---------------------------------------------------------------- 1. Couverture
s = d.cover("Incognito : anonymiser avec un LLM local.",
            "Rétrospective d'un pipeline d'anonymisation", "14.12.26", "Data & IA")
d.notes(s, "Rétrospective du projet Incognito, un outil qui anonymise des PDF sur un portable, sans cloud.\n"
           "20 minutes, puis 5 minutes de questions. Les annexes sont après la clôture.")

# ---------------------------------------------------------------- Intercalaire 1
chapitre("Introduction : anonymiser sans rien laisser sortir", "01",
         "culture-data-indus-vol2-illustration-extraits-plan-de-travail-1-07",
         "Première partie : le besoin, ce qu'on a obtenu avec un LLM seul, et la réponse du talk.")
SECTION = "Introduction"

# ---------------------------------------------------------------- 2. Situation : deux besoins, une contrainte
s = slide("Utiliser l'IA ou publier : il faut d'abord effacer les données personnelles",
          "Deux besoins d'un agent administratif, une même contrainte.")
haut, _, bas, _ = CONTENT.rows([2.0, 0.85, 0.8, None], gap=0)
BESOINS = [("**Utiliser ChatGPT**\nsur ses documents de travail, pour écrire plus vite ses rapports. Impossible tant "
            "qu'ils contiennent des données personnelles.", "logo"),
           ("**Publier les rapports d'EHPAD**\nLe ministre de la Santé a annoncé que tous les rapports d'évaluation "
            "des EHPAD seront rendus publics. [source à compléter]", "jt")]
srcs = []
for z, (texte, kind) in zip(haut.cols(2, gap=0.5), BESOINS):
    srcs.append(d.box(s, *z, ""))
    img, txt = z.pad(0.15).cols([1.5, None], gap=0.2)
    if kind == "logo":
        d.photo_fit(s, IMG / "chatgpt2.jpg", *img.place(1.1, 1.1, "mc"))
    else:
        d.image_slot(s, *img, "JT de TF1 : l'annonce", shape="tl-br")
    d.text(s, *txt, texte, size=10, anchor="middle", line_spacing=1.3)
dst = d.box(s, *bas.place(w=5.8, align="tc"), "**Retirer d'abord les données personnelles** : noms, adresses, "
            "téléphones, emails, sans que le document quitte l'organisation.", size=10.5, fill=TURQ)
d.join(s, srcs, dst, trunk=0.4)
d.text(s, CONTENT.x, bas.bottom + 0.02, CONTENT.w, 0.22, "Logo ChatGPT : OpenAI, domaine public (Wikimedia Commons).",
       size=8, color=NAVY_80)
d.notes(s, "Premier besoin : je suis agent administratif, je vois le potentiel de ChatGPT pour écrire mes rapports, "
           "mais mes documents contiennent des noms, des adresses, des téléphones.\n"
           "Second besoin : la publication. Le ministre de la Santé a annoncé que tous les rapports d'évaluation des "
           "EHPAD seront rendus publics. [à confirmer : nom et date de l'annonce. Vérifié : l'ARS Île-de-France publie "
           "l'ensemble des rapports et décisions de ses contrôles ; le 27 mars 2025, la ministre chargée de "
           "l'Autonomie a rendu publics les résultats du plan de contrôle des EHPAD.]\n"
           "Dans les deux cas : effacer les données personnelles d'abord, sans envoyer le document à un service cloud.")

# ---------------------------------------------------------------- 3. Complication : chiffre héros
s = slide("Seul, un LLM local rate 4 données personnelles sur 10",
            "Gemma 4 E4B utilisé comme détecteur, sur 2 documents de test (7 pages, 35 données).")
voulu, _, eu = CONTENT.cols([2.6, 0.7, None], gap=0)
vz = voulu.place(h=1.3, align="ml")
d.bloc(s, *vz, corners="tl-br", radius=0.4, fill=NAVY_5, title="Ce qu'on voulait",
       body="La qualité d'un ChatGPT, sur un portable, sans cloud.", title_size=12, size=10.5)
d.chevron(s, voulu.right + 0.42, vz.cy, size=0.3)
hero, petits = eu.pad(0.2, 0.1, 0, 0).rows([1.75, None], gap=0.2)
d.text(s, hero.x, hero.y, 2.9, hero.h, "4 sur 10", size=66, bold=True, anchor="middle")
d.text(s, hero.x + 3.0, hero.y, hero.w - 3.0, hero.h,
       "**données personnelles ratées**\n(recall 0,62)", size=13, anchor="middle", line_spacing=1.3)
k1, k2 = petits.cols(2, gap=0.4)
d.kpi(s, k1.x, k1.y + 0.1, k1.w, "~10 min", "pour 7 pages", size=24)
d.kpi(s, k2.x, k2.y + 0.1, k2.w, "F1 0,06", "tel que l'app l'utilisait (0,73 en réparant)", size=24)
d.notes(s, "Ce qu'on voulait : la qualité d'un modèle frontière, mais sur un portable.\n"
           "Ce qu'on a eu avec Gemma 4 E4B seul, notre première version : F1 0,06 tel que l'app l'utilisait, "
           "parce que ses positions dans le texte étaient fausses.\n"
           "Même en réparant les positions : F1 0,73, près de 4 données sur 10 ratées, environ 10 minutes pour 7 pages.\n"
           "Comparaison du 14/12/2026, 3 runs, température 0, seed 42.")

# ---------------------------------------------------------------- 4. Question et réponse
s = d.focus("Un LLM local est-il utile pour anonymiser ?")
d.statement(s, "Oui : un LLM apporte du jugement,\npas de l'autonomie.", y=2.0, h=1.8, size=30)
d.notes(s, "La question de ce talk. La réponse d'abord : oui, un LLM local est utile, mais pour juger, "
           "pas pour faire tout le travail seul.\nLe jugement a un prix, le déterminisme : on le compense en lui "
           "donnant le plus petit travail. Et l'utilisateur garde la main.")

# ---------------------------------------------------------------- 5. Les trois leçons
s = slide("Le LLM juge bien, mais il ne peut pas travailler seul",
            "Trois leçons : la première dit oui, mais, les deux suivantes disent pas seul.")
etiquettes, corps = CONTENT.place(h=3.1, align="ml").top(0.32, gap=0.55)
LECONS = [("Le jugement et son prix", "Le LLM apporte la nuance qu'un NER n'a pas, mais perd la constance "
           "dont l'anonymisation a besoin.", "tl"),
          ("La technique", "Le NER trouve et place, le LLM tranche par 1 ou 0 : ne lui confier que le jugement.",
           "none"),
          ("Les utilisateurs", "Garder leur document, garder la main : la revue humaine peut devenir "
           "l'évaluation.", "br")]
h5 = max(bloc_height(2.86, t, b, title_size=15, size=11, pad=0.3) for t, b, _ in LECONS) + 0.05
cols = corps.place(h=h5, align="tl").cols(3, gap=0)
d.label(s, cols[0].x, etiquettes.y, "Oui, mais", w=cols[0].w, h=0.3, size=10, fill=TURQ)
d.label(s, cols[1].x, etiquettes.y, "Pas seul", w=cols[1].w + cols[2].w, h=0.3, size=10, fill=TURQ_20)
for i, (z, (t, b, c)) in enumerate(zip(cols, LECONS)):
    fill = NAVY if i == 0 else WHITE
    d.bloc(s, *z, corners=c, radius=0.45, fill=fill, title=t, body=b, title_size=15, size=11, pad=0.3)
    d.medaillon(s, z.x + 0.5, z.y, 0.5, text=str(i + 1), fill=TURQ_30, size=13)
d.notes(s, "Trois leçons. La première explique le oui, mais : un LLM apporte la nuance qu'un NER classique n'a "
           "pas, et la paie en déterminisme.\n"
           "Les deux suivantes expliquent le pas seul : la technique d'abord, comment compenser ce prix, "
           "puis ce que veulent les utilisateurs.")

# ---------------------------------------------------------------- Intercalaire 2
chapitre("Leçon 1 : le jugement, et son prix", "02",
         "culture-data-indus-vol2-illustration-extraits-plan-de-travail-1-02",
         "Leçon 1, le oui, mais : ce qu'un LLM apporte qu'un NER classique n'a pas, et ce qu'il coûte.")
SECTION = "Leçon 1 · Le jugement"

# ---------------------------------------------------------------- 6. Leçon 1 : NER vs LLM
s = slide("Le NER voit la forme d'un nom, le LLM juge le contexte",
            "Le même extrait du document de test, lu par GLiNER puis par Gemma.")
extrait, reste = CONTENT.top(0.6, gap=0.35)
d.bloc(s, *extrait, corners="all", radius=0.3, fill=NAVY_5, line=None)
d.text(s, *extrait.pad(0.25, 0), "« …addressed to the **Hearing Officer**… approved by **Mrs. Penelope R. "
       "Hartwell-Whitfield**, Regional Director »", size=11, anchor="middle")
g, _, dr = reste.cols([None, 0.6, None], gap=0)
COLS = [(g, "GLiNER, NER classique", NAVY_10,
         [("Hearing Officer", "personne : faux"), ("Penelope R. Hartwell-Whitfield", "personne : juste")],
         "**Il reconnaît une forme** : majuscules, titre, position. Changer ce qu'il retient : annoter, "
         "réentraîner."),
        (dr, "Gemma, LLM", TURQ,
         [("Hearing Officer", "0 : un intitulé de poste"), ("Penelope R. Hartwell-Whitfield", "1 : une personne")],
         "**Il applique la règle du prompt**, avec deux exemples : « les intitulés de poste ne sont pas des "
         "données personnelles »."),
        ]
for z, titre, fill, lignes, pied in COLS:
    tete, lig, bas = z.rows([0.42, 1.5, None], gap=0)
    d.bloc(s, *tete, corners="top", radius=0.2, fill=fill, title=None)
    d.text(s, *tete.pad(0.2, 0), f"**{titre}**", size=12, anchor="middle")
    for lz, (terme, verdict) in zip(lig.rows(2, gap=0), lignes):
        d.bloc(s, *lz, corners="none", fill=WHITE)
        d.text(s, *lz.pad(0.2, 0), f"« {terme} »\n**{verdict}**", size=10.5, anchor="middle", line_spacing=1.3)
    d.bloc(s, *bas, corners="bottom", radius=0.3, fill=WHITE)
    d.text(s, *bas.pad(0.2, 0.05), pied, size=10, anchor="middle", line_spacing=1.3)
d.chevron(s, g.right + 0.3, reste.y + 0.42 + 0.75, size=0.3)
d.notes(s, "L'anonymisation ne demande pas « est-ce que ça ressemble à un nom ? » mais « est-ce une donnée "
           "personnelle sur quelqu'un, et faut-il la masquer ici ? ». C'est une question de nuance : un poste n'est "
           "pas une personne, l'adresse d'une administration n'est pas celle d'un résident.\n"
           "Le NER classique (spaCy, BERT, GLiNER) voit des indices de forme : majuscules, un titre devant, la place "
           "dans la phrase. « Hearing Officer » a la forme d'un nom propre : il le prend pour une personne.\n"
           "Pour lui apprendre la nuance, il faut l'entraîner : annoter des centaines, voire des milliers d'exemples, "
           "puis réentraîner, et recommencer à chaque changement de règle. Les GLiNER spécialisés données "
           "personnelles sont entraînés sur des milliers de textes synthétiques. GLiNER laisse choisir ses catégories "
           "au lancement, mais une catégorie n'est qu'un mot : « person », « address ». On ne peut pas lui dire "
           "« une adresse, sauf celle d'une administration ».\n"
           "Le LLM, lui, apprend la règle par le prompt : la règle en langage courant, plus quelques exemples "
           "résolus, c'est le few-shot. Notre prompt en a deux : « Mr. Peter Lawson » → 1, « Saint Joseph Medical "
           "Center » et son adresse → 0. Il s'appuie aussi sur ce qu'il sait du monde : un « Hearing Officer » est un "
           "poste. Changer la règle, c'est éditer une ligne et relancer : aucune annotation, aucun entraînement.\n"
           "Pour être juste : un NER entraîné sur nos exemples apprendrait aussi à écarter les postes. La différence, "
           "c'est le coût de chaque changement de règle, et une règle qu'on peut relire.\n"
           "Exemple : GLiNER prend « Hearing Officer » pour une personne ; Gemma le rejette comme intitulé de poste "
           "(la comparaison le confirme : « Hearing Officer » fait partie des intitulés que Gemma retire).")

# ---------------------------------------------------------------- 7. Leçon 1 : preuve en barres
s = slide("Gemma retire les intitulés de poste, sans perdre un seul vrai nom",
            "Détection des personnes, sans Gemma puis avec Gemma : moyenne de 3 runs.")
graph, pied = CONTENT.bottom_band(0.45, gap=0.25)
legende, graph = graph.top(0.3, gap=0.25)
for i, (lab, fill) in enumerate([("Sans Gemma (regex + GLiNER)", NAVY_20), ("Avec Gemma (pipeline actuel)", TURQ)]):
    x = legende.x + i * 3.2
    d._shape(s, MSO_SHAPE.RECTANGLE, x, legende.y + 0.07, 0.22, 0.16, fill=fill, line=None)
    d.text(s, x + 0.3, legende.y, 2.8, 0.3, lab, size=10, anchor="middle")
GROUPES = [("Faux positifs", 6, 2.7, 6, "6", "2,7"), ("Precision", 0.70, 0.84, 1, "0,70", "0,84"),
           ("Recall", 0.93, 0.93, 1, "0,93", "0,93")]
base_y = graph.bottom - 0.4
hmax = graph.h - 0.9
for z, (nom, vb, vc, vmax, lb, lc) in zip(graph.cols(3, gap=0.5), GROUPES):
    bw = 0.75
    x0 = z.cx - bw - 0.08
    for k, (v, lab, fill) in enumerate([(vb, lb, NAVY_20), (vc, lc, TURQ)]):
        h = hmax * v / vmax
        x = x0 + k * (bw + 0.16)
        d._shape(s, MSO_SHAPE.RECTANGLE, x, base_y - h, bw, h, fill=fill, line=None)
        d.text(s, x - 0.1, base_y - h - 0.4, bw + 0.2, 0.36, f"**{lab}**", size=14, align="center")
    d.rule(s, z.x + 0.2, base_y, z.right - 0.2, base_y, color=NAVY)
    d.text(s, z.x, base_y + 0.05, z.w, 0.32, f"**{nom}**", size=11, align="center")
d.text(s, *pied, "2 documents synthétiques anglais, 15 personnes : une détection fait bouger la precision d'environ "
       "6 points. Des résultats indicatifs.", size=9, color=NAVY_80, anchor="middle")
d.notes(s, "Sur les 6 faux positifs de GLiNER sur les personnes, ce sont des intitulés : « Senior HCV Caseworker », "
           "« Hearing Officer », « spouse ».\n"
           "Gemma en retire 3 à 4 selon le run : precision 0,70 → 0,84, F1 0,80 → 0,88, recall inchangé à 0,93.\n"
           "Pipeline entier : precision 0,74 → 0,80, F1 0,84 → 0,88, recall inchangé à 0,97.\n"
           "Même seul, quand Gemma signale quelque chose, il a presque toujours raison (precision 0,89). "
           "Son jugement est bon. Mais on va voir ce qu'il coûte.\n"
           "Erreur restante : « Executive Director » parfois gardé.")

# ---------------------------------------------------------------- 8. Leçon 1 : écrire la règle une fois
s = slide("Écrire la règle une fois, pour le prompt et pour les labels",
            "Aujourd'hui, le prompt de Gemma et les labels de test ne disent pas la même chose.")
tab_z, _, fourche_z = CONTENT.cols([5.2, 0.4, None], gap=0)
ROWS = [["Dans le document", "Labels de test", "Règle du prompt"],
        ["Bureau de l'office du logement", "personnelle", "institutionnelle"],
        ["Bureau de la Social Security", "non", "institutionnelle"],
        ["Adresse de l'hôpital (lieu de travail)", "personnelle", "institutionnelle"],
        ["5318 Bryant Ave., 2e mention", "absente", "personnelle"]]
d.table(s, tab_z.x, tab_z.y + 0.2, tab_z.w, ROWS, col_widths=[2.4, 1.4, 1.4], row_h=0.5, size=10)
d.text(s, tab_z.x, tab_z.y + 0.2 + 5 * 0.5 + 0.25, tab_z.w, 0.65,
       "Trois adresses institutionnelles, trois traitements différents ; une adresse personnelle oubliée.",
       size=10, color=NAVY_80)
fz = fourche_z.place(h=3.3, align="tl").move(dy=0.2)
haut, bas = fz.rows([1.0, None], gap=0.9)
src = d.box(s, *haut, "**Une règle écrite**\nquoi, sur qui, dans quel contexte", size=10.5, fill=NAVY)
cibles = [d.box(s, *z.place(h=1.0, align="tc"), t, size=10) for z, t in
          zip(bas.cols(2, gap=0.3), ["**Le prompt**\nde Gemma", "**Le guide**\nd'annotation"])]
d.fork(s, src, cibles)
d.notes(s, "Le prompt dit : les adresses institutionnelles ne sont pas des données personnelles.\n"
           "Les labels marquent le bureau de l'office du logement (deux fois) et l'hôpital comme personnels, "
           "mais pas le bureau de la Social Security, que le pipeline compte alors comme faux positif.\n"
           "Une adresse personnelle (5318 Bryant Avenue, page 4) manque dans les labels : une bonne détection "
           "est comptée comme une erreur.\n"
           "La prochaine fois : écrire la règle une fois, avec les utilisateurs, et s'en servir pour le prompt "
           "et pour le guide d'annotation.")

# ---------------------------------------------------------------- 9. Leçon 1 : le prix du jugement
s = slide("Le prix : ni constant, ni bien formaté, ni précis sur les positions",
            "Gemma 4 E4B utilisé seul comme détecteur, sur les 7 pages de test : ce qu'un NER garantit, lui non.")
corps, bas = CONTENT.bottom_band(0.55, gap=0.3)
FAIBLESSES = [("20 à 24", "Pas constant.", "Détections justes d'un run à l'autre, même texte, température 0, "
               "seed fixe. Un NER rend toujours la même réponse.", "tl"),
              ("6,5 %", "Mal formaté.", "JSON invalide sur 11 à 14 blocs sur 200 : ces blocs sont perdus. Un NER "
               "rend toujours des spans.", "none"),
              ("1 sur 22", "Mal placé.", "Une seule position juste sur ~22 détections correctes. Un NER donne des "
               "positions exactes.", "br")]
for z, (chiffre, lead, texte, c) in zip(corps.place(h=2.35, align="tl").cols(3, gap=0), FAIBLESSES):
    d.bloc(s, *z, corners=c, radius=0.45, fill=WHITE)
    inner = z.pad(0.3, 0.25)
    d.text(s, inner.x, inner.y, inner.w, 0.85, f"**{chiffre}**", size=28, anchor="middle")
    d.text(s, inner.x, inner.y + 1.0, inner.w, inner.h - 1.0, f"**{lead}** {texte}", size=11, line_spacing=1.35)
d.takeaway(s, "Son jugement reste bon : quand il signale une donnée, il a presque toujours raison (precision 0,89).",
           picto="cible", y=corps.y + 2.35 + 0.45)
d.notes(s, "Le revers de la nuance : un LLM est moins déterministe qu'un NER. Or un process d'anonymisation a "
           "besoin de trois choses qu'un NER donne par construction.\n"
           "1. La constance. Même texte, température 0, seed 42 : Gemma trouve 20, 21 ou 24 données justes selon le "
           "run, recall de 0,57 à 0,69. Probablement les requêtes parallèles regroupées sur le GPU. Et l'app "
           "elle-même ne fixe ni température ni seed : en production, c'est pire. Le NER rend la même réponse à "
           "chaque fois : un seul run suffit à le mesurer.\n"
           "2. Une sortie formatée. Notre V1 demandait un JSON : il est invalide sur 11 à 14 blocs sur 200, environ "
           "6,5 %. Un bloc au JSON cassé, ce sont des données qui ne seront pas masquées. Le NER rend des spans "
           "typés, pas du texte à parser.\n"
           "3. Des positions exactes. Pour masquer, il faut savoir quels caractères effacer. Sur ~22 détections "
           "correctes, une seule avait les bonnes positions : F1 0,06 tel que l'app l'utilisait. Raison : un LLM lit "
           "des tokens, pas des caractères ; pour donner une position, il doit compter ce qu'il ne voit pas. "
           "Un NER classe chaque token, et le tokenizer ramène chaque token à ses positions dans le texte : "
           "les positions sont exactes par construction. Il peut se tromper sur les bornes, par exemple inclure "
           "« Mr. », mais il pointe toujours le texte qu'il a vu.\n"
           "Même la réparation dépend du LLM : on recherche le texte qu'il renvoie dans le bloc. S'il reformule, "
           "la détection est perdue.\n"
           "Le prompt V1 parle de « texte français » sur un corpus anglais : à dire, c'est la version honnête.\n"
           "Transition : son jugement est bon, sa constance non. Leçon 2 : comment garder l'un sans dépendre de "
           "l'autre.")

# ---------------------------------------------------------------- Intercalaire 3
chapitre("Leçon 2 : ne lui confier que le jugement", "03",
         "culture-data-indus-vol2-illustration-extraits-plan-de-travail-1",
         "Leçon 2, le premier pas seul : la technique, ou comment compenser le prix du jugement.")
SECTION = "Leçon 2 · La technique"

# ---------------------------------------------------------------- 10. Leçon 2 : pipeline
s = slide("Donner au LLM le plus petit travail qui demande du jugement",
            "Les outils déterministes trouvent, Gemma tranche par 1 ou 0, l'humain valide.")
schema, banniere = CONTENT.bottom_band(0.55, gap=0.25)
noeuds, preuves = schema.rows([1.45, None], gap=0.45)
pdf_z, _, det_z, _, cand_z, _, gem_z, _, rev_z = noeuds.cols([0.85, 0.8, 1.5, 0.8, 1.05, 0.5, 1.45, 0.5, None],
                                                              gap=0)
pdf = d.box(s, *pdf_z.place(h=0.6, align="ml"), "**PDF**", size=10)
dets = [d.box(s, *z, t, size=9.5) for z, t in zip(det_z.rows(2, gap=0.35),
                                                  ["**Regex**\ntéléphones, emails", "**GLiNER**\nnoms, adresses"])]
cand = d.box(s, *cand_z.place(h=0.7, align="ml"), "**Candidats**", size=10)
gem = d.box(s, *gem_z.place(h=0.8, align="ml"), "**Gemma : 1 ou 0**\nnoms seulement", size=10, fill=TURQ)
rev = d.box(s, *rev_z.place(h=0.7, align="ml"), "**Revue humaine**", size=10)
d.fork(s, pdf, dets)
d.join(s, dets, cand)
d.connect(s, cand, gem)
d.connect(s, gem, rev)
for z, texte in [(det_z, "**20 s, recall 0,97.** Positions exactes, même réponse à chaque run."),
                 (gem_z, "**19 appels au lieu de 200.** Il lit le bloc de texte et la liste des candidats."),
                 (rev_z, "**Gemma en échec :** on garde le caviardage.")]:
    pz = Frame(z.x - 0.1, preuves.y, min(z.w + 0.2, 9.2 - (z.x - 0.1)), preuves.h)
    d.bloc(s, *pz, corners="tr", radius=0.3, fill=WHITE)
    d.text(s, *pz.pad(0.12, 0.1), texte, size=9.5, line_spacing=1.3)
    d.rule(s, z.cx, noeuds.bottom + 0.02, z.cx, preuves.y, dash=True)
d.banner(s, *banniere, "**Gemma n'ajoute rien : il retire des faux positifs.** La precision monte, pas le recall.",
         size=10.5)
d.notes(s, "Chaque faiblesse de la leçon 1 a sa parade. Positions : c'est GLiNER et les regex qui les donnent. "
           "Format : Gemma ne répond que 1 ou 0. Constance : si Gemma varie, seule la precision varie, "
           "le recall reste celui de GLiNER.\n"
           "Regex pour les téléphones et emails, GLiNER pour les noms et adresses, déduplication, "
           "puis Gemma relit seulement les candidats « personne ».\n"
           "Il reçoit le bloc de texte et une liste numérotée de candidats, et répond 1 ou 0 pour chacun ; "
           "lots de 10, 5 appels en parallèle.\n"
           "Il ne trouve jamais rien de nouveau : il améliore la precision, jamais le recall.\n"
           "Si Gemma échoue ou saute un candidat, le candidat reste caviardé : choix de sécurité pour la vie privée.")

# ---------------------------------------------------------------- 11. Leçon 2 : tableau A / B / C
s = slide("Même modèle, plus petit travail : F1 0,73 → 0,88, 10 min → 1 min",
            "Trois configurations sur les mêmes 2 documents (7 pages, 35 données).")
ROWS = [["Configuration", "Precision", "Recall", "F1", "Temps", "Appels Gemma"],
        ["A. Gemma seul, tel que l'app l'utilisait", "1,00", "0,03", "0,06", "~10 min", "200"],
        ["A. Gemma seul, positions réparées", "0,89", "0,62", "0,73", "~10 min", "200"],
        ["B. Regex + GLiNER", "0,74", "0,97", "0,84", "20 s", "0"],
        ["C. Regex + GLiNER + Gemma (actuel)", "0,80", "0,97", "0,88", "~1 min", "19"]]
tz = CONTENT.pad(0, 0.15, 0, 0)
d.table(s, tz.x, tz.y, tz.w, ROWS, col_widths=[3.4, 1.0, 1.0, 0.9, 1.1, 1.2], row_h=0.48, size=10.5)
cz = Frame(tz.x - 0.08, tz.y + 4 * 0.48 - 0.02, tz.w + 0.16, 0.52)
d._shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, *cz, fill=None, line=TURQ, line_w=2.25, adj=[0.2])
d.text(s, tz.x, tz.y + 5 * 0.48 + 0.45, tz.w, 0.5,
       "Moyenne de 3 runs Gemma, température 0, seed 42. Résultats indicatifs : 35 données au total.",
       size=9, color=NAVY_80)
d.notes(s, "La ligne à retenir : même modèle, F1 0,73 → 0,88, et 10 minutes → 1 minute, 200 appels → 19.\n"
           "C'est aussi le dernier défaut du LLM seul, la lenteur : 10 minutes pour 7 pages, environ 29 fois "
           "plus que regex + GLiNER.\n"
           "B montre que GLiNER fait la découverte : recall 0,97 en 20 secondes.\n"
           "C montre ce que Gemma ajoute : la precision, sans perte de recall.\n"
           "Ces chiffres dépendent d'une correction de l'extracteur PDF (lignes jointes par un retour à la ligne, commit bf32760).")

# ---------------------------------------------------------------- 12. Leçon 2 : un verdict, pas une position
s = slide("Demander au LLM un verdict, jamais une position dans le texte",
            "La même tâche, posée à Gemma dans la V1 puis dans le pipeline actuel.")
haut, bas = CONTENT.bottom_band(0.55, gap=0.25)
g, _, dr = haut.cols([None, 0.5, None], gap=0)
d.label(s, g.x, g.y, "V1 : Gemma détecte", h=0.28, size=10, fill=NAVY_10)
d.label(s, dr.x, dr.y, "Actuel : Gemma juge", h=0.28, size=10, fill=TURQ)
V1 = [("Vous", "Extrais toutes les données personnelles de ce texte. Renvoie un JSON avec, pour chacune, "
       "le texte et ses positions de début et de fin."),
      ("Le modèle", "[{\"text\": \"Mr. James R. Calloway\", \"start\": 212, \"end\": 233}, …]\n"
       "positions fausses, JSON parfois invalide")]
ACTUEL = [("Vous", "Texte : « Sincerely, Eleanor S. Reinholt, Claims Authorization Specialist »\n"
           "Candidats : 1. « Eleanor S. Reinholt »  2. « Claims Authorization Specialist »"),
          ("Le modèle", "1: 1\n2: 0")]
heights = [0.95, 0.75]
d.chat(s, g.x, g.y + 0.45, g.w, V1, size=9.5, heights=heights)
d.chat(s, dr.x, dr.y + 0.45, dr.w, ACTUEL, size=9.5, heights=heights)
d.chevron(s, g.right + 0.25, g.y + 1.3, size=0.3)
d.text(s, g.x, haut.bottom - 0.3, haut.w, 0.3, "Exemples illustratifs, d'après les prompts réels de la V1 et du "
       "pipeline actuel.", size=9, color=NAVY_80)
d.banner(s, *bas, "**Et mesurer le LLM seul d'abord** : sa place dans le pipeline vient des données, pas de "
         "l'intuition.", picto="chrono-1", size=10.5)
d.notes(s, "Ne jamais demander à un LLM des positions de caractères : on a vu pourquoi, il compte des "
           "caractères qu'il ne voit pas. Un outil déterministe trouve les spans, le LLM rend un verdict.\n"
           "Contraindre la sortie : 1 ou 0, ou la sortie structurée d'Ollama ; fixer température et seed.\n"
           "Quand le LLM échoue, garder le caviardage.\n"
           "Mesurer le LLM seul d'abord : c'est ce qui nous a montré où le mettre.\n"
           "Les bulles sont illustratives ; les prompts sont ceux de v1_detector.py et de config.py.")

# ---------------------------------------------------------------- Intercalaire 4
chapitre("Leçon 3 : les utilisateurs veulent garder la main", "04",
         "culture-data-indus-vol2-illustration-extraits-plan-de-travail-1-03",
         "Leçon 3, le second pas seul : ce que veulent les utilisateurs.")
SECTION = "Leçon 3 · Les utilisateurs"

# ---------------------------------------------------------------- 13. Leçon 3 : message
s = slide("Ce que les utilisateurs attendent vraiment")
d.statement(s, "Les utilisateurs veulent garder leur document et garder la main.", y=1.5, h=1.5, size=26)
for z, (p, t) in zip(CONTENT.pad(1.4, 2.0, 1.4, 0.2).cols(2, gap=0.8),
                     [("doc-word", "**Continuer à travailler**\nsur leur document"),
                      ("usbilite", "**Décider eux-mêmes**\nde ce qui est caviardé")]):
    d.picto(s, p, z.cx - 0.35, z.y, 0.7)
    d.text(s, z.x, z.y + 0.85, z.w, 0.7, t, size=12, align="center", line_spacing=1.3)
d.notes(s, "Troisième leçon : un document anonymisé ne suffit pas.\n"
           "Les utilisateurs veulent continuer à travailler sur leur document, et rester maîtres de ce qui est "
           "caviardé.\nC'est pour ça qu'on avait commencé par Word.")

# ---------------------------------------------------------------- 14. Leçon 3 : preuve
s = slide("L'original revient, mais un nom oublié ne se corrige pas",
            "Le premier besoin est couvert, le second à moitié.")
gz, dz = CONTENT.cols(2, gap=0)
d.bloc(s, *gz, corners="tl", radius=0.45, fill=WHITE)
d.bloc(s, *dz, corners="br", radius=0.45, fill=WHITE)
gi = gz.pad(0.25, 0.2)
d.text(s, gi.x, gi.y, gi.w, 0.4, "**Garder son document**", size=13)
img_z, txt_z = gi.top(0.42)[1].rows([1.9, None], gap=0.15)
w1, _, w2 = img_z.cols([None, 0.4, None], gap=0)
d.image_slot(s, *w1, "Word d'origine, mise en page cassée", shape="tl-br")
d.chevron(s, w1.right + 0.22, img_z.cy, size=0.24)
d.photo(s, IMG / "ssa_redacted_p1.png", *w2, shape="tl-br", anchor="tc")
d.text(s, *txt_z, "**Word abandonné pour PDF** : la mise en page cassée faisait rejeter le document. "
       "**Mode réversible** : un mot de passe restitue l'original.", size=9.5, line_spacing=1.3)
di = dz.pad(0.25, 0.2)
d.text(s, di.x, di.y, di.w, 0.4, "**Garder la main**", size=13)
img_z, puces_z = di.top(0.42)[1].rows([1.9, None], gap=0.15)
d.image_slot(s, *img_z, "Écran de revue d'Incognito", shape="tl-br")
c1, c2, ex = puces_z.rows([0.27, 0.27, None], gap=0.08)
d.chip(s, c1.x, c1.y, c1.w, "Ignorer un faux positif : possible", h=0.27)
d.label(s, c2.x, c2.y, "Ajouter une donnée oubliée : impossible", w=c2.w, h=0.27, size=9, fill=NAVY_10)
d.text(s, *ex, "Ex. : « Thomas R. Calderón », raté dans un tableau.",
       size=9.5, line_spacing=1.3)
d.notes(s, "Garder son document : on a commencé par Word, mais déplacer les formes cassait la mise en page, "
           "et le document était rejeté avant qu'on regarde l'anonymisation. [à confirmer : retours des utilisateurs]\n"
           "Passage au PDF, avec un vrai effacement (pdftotext ne rend rien) et un mode réversible : le fichier .pdfkey "
           "garde l'original chiffré (AES-256-GCM, Argon2id) ; avec le mot de passe, l'original revient.\n"
           "La capture est un vrai PDF de test caviardé par le pipeline actuel. On y voit aussi que le caviardage couvre "
           "le bloc de texte entier, pas seulement la donnée.\n"
           "Garder la main : l'écran de revue permet d'ignorer un faux positif, mais pas d'ajouter un oubli. "
           "Or l'oubli est l'erreur dangereuse : « Thomas R. Calderón », le conjoint, raté dans un tableau.")

# ---------------------------------------------------------------- 15. Leçon 3 : la revue comme évaluation
s = slide("Faire de la revue humaine une évaluation, sans sortir de données",
            "Pas encore construit : c'est ce que nous ferions ensuite.")
cyc, droite = CONTENT.cols([4.9, None], gap=0.4)
d.cycle(s, cyc.cx, cyc.cy, ["L'utilisateur revoit", "Il ignore ou ajoute", "Compteurs locaux", "Pipeline réglé"],
        w=1.55, h=0.5, rx=1.6, ry=1.3, key=2, size=9.5)
d.text(s, cyc.cx - 0.85, cyc.cy - 0.38, 1.7, 0.76, "**Une évaluation**\nsur de vrais documents français",
       size=9.5, align="center", anchor="middle", line_spacing=1.2)
REGLES = [("Ajouter un oubli,", "pas seulement ignorer un faux positif.", "tl"),
          ("Compter, pas copier :", "des chiffres par type et par document, aucun contenu.", "none"),
          ("Pas gratuit :", "cela coûte le temps de revue de l'utilisateur.", "br")]
for z, (lead, texte, c) in zip(droite.rows(3, gap=0), REGLES):
    d.bloc(s, *z, corners=c, radius=0.35, fill=WHITE)
    d.text(s, *z.pad(0.25, 0.1), f"**{lead}** {texte}", size=11, anchor="middle", line_spacing=1.3)
d.notes(s, "La suite : laisser l'utilisateur ajouter une donnée oubliée, pas seulement ignorer.\n"
           "Compter les corrections localement, des chiffres seulement : ignorées, ajoutées, par type et par document.\n"
           "On obtient une évaluation sur de vrais documents français qui ne quittent jamais la machine : "
           "le jeu de test que la contrainte de confidentialité nous a empêchés de construire.\n"
           "Ce n'est pas gratuit : ça coûte le temps de revue. Et ce n'est pas encore construit.")

# ---------------------------------------------------------------- Intercalaire 5
chapitre("Conclusion : du jugement, pas de l'autonomie", "05",
         "culture-data-indus-vol2-illustration-extraits-plan-de-travail-1-04",
         "Conclusion : la synthèse, les chiffres à retenir et la suite.")
SECTION = "Conclusion"

# ---------------------------------------------------------------- 16. Synthèse : manifeste
s = slide("Un LLM apporte du jugement,\npas de l'autonomie.", zone=Frame(1.6, 0.4, 6.8, 0.95), size=22)
d.frise(s, [(0.95, 1.55), (0.95, 4.85), (9.05, 4.85), (9.05, 1.55)],
        ["intelligence-artificielle", "balance-1", "chrono-2", "cadenas-close", "ordinateur-portable",
         "usbilite", "cycle", "docksheets"], size=0.5)
d.text(s, 1.7, 1.85, 6.6, 2.7,
       "**Mettre le LLM là où il faut du jugement**, et écrire la règle une fois, pour le prompt et les labels.\n"
       "**Ne jamais lui donner tout le travail** : les outils trouvent, le LLM juge, on le mesure seul d'abord.\n"
       "**Faire de la revue humaine une évaluation** : chaque correction est un label qu'on n'a pas à créer.",
       size=13, anchor="middle", line_spacing=1.6)
d.notes(s, "En synthèse : oui, un LLM apporte ce que le NER classique ne sait pas faire, juger en contexte en suivant "
           "une règle écrite, sans réentraînement.\nMais il le paie en déterminisme : pas constant, sortie fragile, "
           "positions fausses, et lent. Il ne peut pas travailler seul, "
           "et les utilisateurs veulent plus que l'anonymisation : continuer à travailler sur leur document et garder "
           "la main.\nTrois pratiques à emporter, une par leçon.")

# ---------------------------------------------------------------- 17. Chiffres et perspectives
s = slide("À retenir : même LLM, plus petit travail")
band, bas = CONTENT.rows([1.35, None], gap=0.35)
d.bloc(s, *band, corners="tl-br", radius=0.45, fill=NAVY)
for z, (v, l) in zip(band.pad(0.35, 0.3).cols(3, gap=0.4),
                     [("10 → 1 min", "pour 7 pages"), ("0,73 → 0,88", "de F1"), ("200 → 19", "appels à Gemma")]):
    d.kpi(s, z.x, z.y, z.w, v, l, size=24, dark=True)
etiq, blocs = bas.top(0.3, gap=0.15)
d.label(s, etiq.x, etiq.y, "Et ensuite", h=0.28, size=10, fill=TURQ)
PERSP = [("Un modèle dédié pour trouver", "OpenAI Privacy Filter, open-weight, étiquette directement le texte ; "
          "Gemma gardé pour juger.", "tl"),
         ("GLiNER fine-tuné en français", "entraîné et évalué avec les corrections de l'écran de revue.", "br")]
for z, (t, b, c) in zip(blocs.place(h=1.3, align="tl").cols(2, gap=0), PERSP):
    d.bloc(s, *z, corners=c, radius=0.4, fill=WHITE, title=t, body=b, title_size=12, size=10.5, pad=0.25)
d.notes(s, "Le chiffre à retenir : même LLM, plus petit travail. De 10 minutes à 1, de F1 0,73 à 0,88, "
           "de 200 appels à 19.\n"
           "Et ensuite : OpenAI Privacy Filter (avril 2026, Apache 2.0, 1,5 milliard de paramètres dont 50 millions "
           "actifs) pour trouver, avec des positions exactes et sans JSON à casser ; Gemma gardé pour juger. "
           "[à vérifier : support du français]\n"
           "Et GLiNER fine-tuné sur du français, avec les corrections de l'écran de revue comme données.\n"
           "Questions ?")

# ---------------------------------------------------------------- 18. Clôture
s = d.closing()
d.notes(s, "Merci. Questions ? Les annexes sont juste après.")

SECTION = "Annexes"

# ---------------------------------------------------------------- A1. Corpus et méthode
s = slide("2 documents, 35 données : des résultats indicatifs",
            "Annexe : corpus, méthode et résultats par type de donnée.")
meth, tab = CONTENT.place(h=2.7, align="tl").cols([3.0, None], gap=0.4)
d.bloc(s, *meth, corners="tl-br", radius=0.4, fill=NAVY_5, line=None, title="Méthode",
       body="- 2 PDF synthétiques anglais, 7 pages\n- 35 données : 15 personnes, 10 adresses, 5 téléphones, 5 emails\n"
            "- Correspondance : même page, même bloc, même type, 1 caractère commun\n"
            "- Gemma : 3 runs, température 0, seed 42\n- Une détection : environ 6 points de precision sur les personnes",
       title_size=12, size=9.5, pad=0.25)
ROWS = [["Type", "A réparé", "B", "C"],
        ["Personne", "0,97 / 0,60 / 0,74", "0,70 / 0,93 / 0,80", "0,84 / 0,93 / 0,88"],
        ["Adresse", "0,71 / 0,50 / 0,59", "0,63 / 1,00 / 0,77", "0,63 / 1,00 / 0,77"],
        ["Téléphone", "0,93 / 0,67 / 0,75", "1,00 / 1,00 / 1,00", "1,00 / 1,00 / 1,00"],
        ["Email", "1,00 / 0,87 / 0,93", "1,00 / 1,00 / 1,00", "1,00 / 1,00 / 1,00"]]
d.table(s, tab.x, tab.y, tab.w, ROWS, col_widths=[0.95, 1.42, 1.42, 1.41], row_h=0.45, size=9.5)
d.text(s, tab.x, tab.y + 5 * 0.45 + 0.3, tab.w, 0.6, "A : Gemma seul. B : regex + GLiNER. C : B avec Gemma. "
       "Chaque case : precision / recall / F1.", size=9, color=NAVY_80)
d.notes(s, "Les chiffres viennent de docs/pipeline_comparison (14/12/2026). Le corpus sert aussi au réglage : "
           "les résultats sont indicatifs.")

# ---------------------------------------------------------------- A2. Questions probables
s = slide("Un modèle anglais, pas de tests en français : ce qu'on sait",
            "Annexe : les deux questions qu'on nous posera.")
QR = [("Pourquoi un GLiNER anglais sur des documents français ?",
       "knowledgator/gliner-pii-large-v1.0 (base DeBERTa-v3, anglaise) a battu le GLiNER multilingue sur notre "
       "corpus anglais. La littérature : un modèle propre au français gagne peu (CamemBERT 89,1 contre 87,4 F1 "
       "pour mBERT) ; les données dans la langue cible comptent plus. Pas encore validé en français.", "tl"),
      ("Pourquoi pas de documents de test français ?",
       "La première évaluation portait sur 5 vrais documents d'EHPAD. Ils contiennent de vraies données "
       "personnelles et ne peuvent pas être partagés : l'évaluation partageable est passée sur 2 documents "
       "américains synthétiques. La revue comme évaluation (leçon 3) est notre réponse.", "br")]
hq = max(bloc_height(4.3, q, r, title_size=12, size=10, pad=0.3) for q, r, _ in QR)
for z, (q, r, c) in zip(CONTENT.place(h=hq, align="ml").cols(2, gap=0), QR):
    d.bloc(s, *z, corners=c, radius=0.45, fill=WHITE, title=q, body=r, title_size=12, size=10, pad=0.3)
d.notes(s, "Sources : huggingface.co/knowledgator/gliner-pii-large-v1.0 ; arxiv.org/abs/1911.03894 (CamemBERT) ; "
           "arxiv.org/abs/2601.06347 (étude NER multilingue 2026). Commits 5975699 et 81b374e.")

# ---------------------------------------------------------------- A3. Pistes
s = slide("Trois pistes pour la suite, de la plus simple à la plus lourde",
            "Annexe : ce qu'on essaierait ensuite.")
PISTES = [("Des labels leurres dans GLiNER", "Ajouter « intitulé de poste » et « organisation », puis les écarter : "
           "« Hearing Officer » n'aurait plus à tomber dans « personne ». Petit changement.", WHITE, "tl"),
          ("OpenAI Privacy Filter", "Open-weight, Apache 2.0 ; étiquette le texte directement, 8 catégories ; "
           "F1 0,96 annoncé sur PII-Masking-300k. Français à vérifier.", TURQ_10, "none"),
          ("GLiNER fine-tuné en français", "Comme GLiNER2-PII (4 910 textes synthétiques, 7 langues dont le "
           "français). La famille GLiNER2 évolue vite.", WHITE, "br")]
hp = max(bloc_height(2.86, t, b, title_size=12, size=10.5, pad=0.3) for t, b, _, _ in PISTES)
for z, (t, b, fill, c) in zip(CONTENT.place(h=hp, align="ml").cols(3, gap=0), PISTES):
    d.bloc(s, *z, corners=c, radius=0.45, fill=fill, title=t, body=b, title_size=12, size=10.5, pad=0.3)
d.notes(s, "Sources : openai.com/index/introducing-openai-privacy-filter ; arxiv.org/abs/2507.18546 (GLiNER2) ; "
           "arxiv.org/abs/2605.09973 (GLiNER2-PII) ; huggingface.co/datasets/E3-JSI/synthetic-multi-pii-ner-v1.")

d.save(str(HERE / "retro-incognito.pptx"))
