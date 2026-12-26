import streamlit as st
from chargement import lire_documents
from decoupage import decouper
from recherche import indexer
from assistant import repondre

st.title("Mon assistant de cours")

@st.cache_resource            # indexation faite une seule fois
def preparer():
    morceaux = decouper(lire_documents())
    return morceaux, indexer(morceaux)

morceaux, vecteurs = preparer()
question = st.text_input("Pose ta question")

if question:
    with st.spinner("Recherche en cours..."):
        texte, trouves = repondre(question, morceaux, vecteurs)
    st.write(texte)
    with st.expander("Voir les extraits utilisés"):
        for m, score in trouves:
            st.markdown(f"**{m['source']}** (score {score:.2f})")
            st.write(m["texte"])
