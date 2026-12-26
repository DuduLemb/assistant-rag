import numpy as np
from sentence_transformers import SentenceTransformer
from chargement import lire_documents
from decoupage import decouper

modele = SentenceTransformer("intfloat/multilingual-e5-small")

def indexer(morceaux):
    """Transforme chaque morceau en vecteur (embedding)."""
    textes = ["passage: " + m["texte"] for m in morceaux]
    return modele.encode(textes, normalize_embeddings=True)

def chercher(question, morceaux, vecteurs, k=3):
    """Renvoie les k morceaux les plus proches de la question."""
    q = modele.encode("query: " + question, normalize_embeddings=True)
    scores = vecteurs @ q                # similarité cosinus
    meilleurs = np.argsort(scores)[::-1][:k]
    return [(morceaux[i], float(scores[i])) for i in meilleurs]

if __name__ == "__main__":
    morceaux = decouper(lire_documents())
    vecteurs = indexer(morceaux)
    for m, s in chercher("Qu'est-ce que le surapprentissage ?",
                         morceaux, vecteurs):
        print(round(s, 3), m["source"], "|", m["texte"][:80])
