# Assistant de cours (RAG)

Un assistant qui répond à des questions à partir de mes documents de cours et **cite ses sources**.

![Interface de l'assistant](capture.png)

## Fonctionnement

```
Documents (PDF, TXT) → Découpage → Embeddings → Index
Question → Recherche des 3 meilleurs passages → Gemini → Réponse sourcée
```

- **Embeddings :** `intfloat/multilingual-e5-small`, exécuté en local
- **Recherche :** similarité cosinus avec NumPy
- **Réponse :** API Gemini (`gemini-3.8-flash`, avec `gemini-3.5-flash-lite` en secours)
- **Interface :** Streamlit

## Installation (Windows)

```bash
git clone https://github.com/DuduLemb/assistant-rag.git
cd assistant-rag
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Créer un fichier `.env` à la racine avec sa propre clé ([Google AI Studio](https://aistudio.google.com)) :

```
GEMINI_API_KEY=votre_cle
```

Placer ses documents dans `docs/`, puis :

```bash
streamlit run app.py     # interface web
python assistant.py      # version terminal
python evaluation.py     # évaluation de la recherche
```

## Évaluation

On vérifie que le passage classé premier contient l'information attendue, avec deux tailles de morceaux.

![Résultats de l'évaluation](evaluation.png)

**Interprétation :** les deux réglages (60 et 200 mots) réussissent 100 % des questions. Il n'y a aucun désaccord entre eux (test de McNemar exact : p = 1,000), donc ce test ne permet pas de les départager. Ce score montre surtout que le jeu de test est petit et facile ; il ne garantit pas le même résultat sur d'autres documents.

## Limites

- Les PDF scannés ne sont pas lus (pas d'OCR) et les tableaux peuvent être mal extraits.
- Le jeu de test est réduit et évalue la recherche, pas la qualité des réponses.
- Le modèle peut se tromper : vérifier les sources.
- Les passages retrouvés sont envoyés à l'API Gemini : ne pas y mettre de données confidentielles.

## Pistes d'amélioration

- Questions de test plus nombreuses et plus difficiles
- Base vectorielle (pgvector ou Chroma)
- Réordonnancement des passages (reranking)

## Auteur

**Lembe Enrique Duhane**, élève ingénieur à CESI Lille · [GitHub](https://github.com/DuduLemb)
