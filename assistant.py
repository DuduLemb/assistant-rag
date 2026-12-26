import time
from dotenv import load_dotenv
from google import genai
from google.genai import errors
from chargement import lire_documents
from decoupage import decouper
from recherche import indexer, chercher

load_dotenv()
client = genai.Client()

CONSIGNE = """Tu es un assistant d'étude.
Réponds uniquement à partir des EXTRAITS ci-dessous.
Cite la source entre crochets, par exemple [cours.pdf].
Si la réponse n'y est pas, dis : "Je ne trouve pas cette information."

EXTRAITS :
{extraits}

QUESTION : {question}"""

def repondre(question, morceaux, vecteurs):
    trouves = chercher(question, morceaux, vecteurs)
    extraits = "\n\n".join(
        f"[{m['source']}] {m['texte']}" for m, _ in trouves)
    prompt = CONSIGNE.format(extraits=extraits, question=question)

    for modele in ["gemini-3.8-flash", "gemini-3.8-flash",
                   "gemini-3.5-flash-lite"]:
        try:
            reponse = client.models.generate_content(
                model=modele, contents=prompt)
            return reponse.text, trouves
        except errors.ServerError:
            print(modele, "indisponible, nouvel essai...")
            time.sleep(5)

    return "Service surchargé, réessaie plus tard.", trouves

if __name__ == "__main__":      # collé à gauche, sans espace
    morceaux = decouper(lire_documents())
    vecteurs = indexer(morceaux)
    while True:
        question = input("\nTa question (ou 'fin') : ")
        if question == "fin":
            break
        print(repondre(question, morceaux, vecteurs)[0])