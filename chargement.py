from pathlib import Path
from pypdf import PdfReader

def lire_documents(dossier="docs"):
    """Renvoie une liste de (nom_du_fichier, texte)."""
    documents = []
    for fichier in sorted(Path(dossier).iterdir()):
        if fichier.suffix.lower() == ".pdf":
            pages = PdfReader(fichier).pages
            texte = "\n".join(p.extract_text() or "" for p in pages)
        elif fichier.suffix.lower() in [".txt", ".md"]:
            texte = fichier.read_text(encoding="utf-8")
        else:
            continue            # on ignore les autres formats
        documents.append((fichier.name, texte))
    return documents

if __name__ == "__main__":
    for nom, texte in lire_documents():
        print(nom, "->", len(texte.split()), "mots")
