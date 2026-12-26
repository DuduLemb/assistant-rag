import matplotlib.pyplot as plt
from scipy.stats import binomtest
from chargement import lire_documents
from decoupage import decouper
from recherche import indexer, chercher

# (question, mot ou expression qui DOIT figurer dans les extraits)
TESTS = [
    ("Qu'est-ce que le surapprentissage ?", "par coeur"),
    ("À quoi sert le jeu de test ?", "jamais vues"),
    ("Que mesure le rappel ?", "vrais positifs retrouvés"),
    ("Qu'est-ce qu'une hallucination ?", "invente"),
    ("Que fait une régression ?", "valeur numérique"),
    ("Qu'est-ce qu'un token ?", "bout de texte"),
]   # ajoute au moins 20 questions sur TES documents

def evaluer(taille):
    """Pour chaque question : True si la bonne info est retrouvée."""
    morceaux = decouper(lire_documents(), taille, taille // 5)
    vecteurs = indexer(morceaux)
    resultats = []
    for question, attendu in TESTS:
        trouves = chercher(question, morceaux, vecteurs, k=1)
        texte = " ".join(m["texte"].lower() for m, _ in trouves)
        resultats.append(attendu.lower() in " ".join(texte.split()))
    return resultats

petit, grand = evaluer(60), evaluer(200)
scores = [100 * sum(r) / len(r) for r in (petit, grand)]

# Graphique
fig, ax = plt.subplots(figsize=(6, 4))
barres = ax.bar(["60 mots", "200 mots"], scores,
                color=["#12877F", "#14274E"])
ax.bar_label(barres, fmt="%.0f %%", padding=3)
ax.set_ylim(0, 110)
ax.set_ylabel("Questions réussies (%)")
ax.set_title("Quelle taille de morceau retrouve le mieux ?")
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig("evaluation.png", dpi=200)

# Test de McNemar exact : on regarde les questions où ils diffèrent
a_seul = sum(p and not g for p, g in zip(petit, grand))
b_seul = sum(g and not p for p, g in zip(petit, grand))
n = a_seul + b_seul
p_value = binomtest(a_seul, n, 0.5).pvalue if n else 1.0
print(f"Scores : {scores[0]:.0f} % contre {scores[1]:.0f} %")
print(f"Désaccords : {a_seul} et {b_seul} | p-value = {p_value:.3f}")
