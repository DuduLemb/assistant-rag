from chargement import lire_documents

def decouper(documents, taille=150, chevauchement=30):
    """Coupe chaque texte en morceaux de 'taille' mots."""
    morceaux = []
    pas = taille - chevauchement
    for nom, texte in documents:
        mots = texte.split()
        for debut in range(0, len(mots), pas):
            bout = " ".join(mots[debut:debut + taille])
            morceaux.append({"source": nom, "texte": bout})
            if debut + taille >= len(mots):
                break
    return morceaux

if __name__ == "__main__":
    m = decouper(lire_documents())
    print(len(m), "morceaux")
    print(m[0]["texte"][:200])
