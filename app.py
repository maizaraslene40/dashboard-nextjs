import streamlit as st
import pickle
import numpy as np

# Charger le modèle entraîné
model = pickle.load(open("model.pkl", "rb"))

st.title("Prédiction du prix des maisons 🏡")

# Entrées utilisateur
surface = st.number_input("Surface (m²)", min_value=10, max_value=1000, step=1)
chambres = st.number_input("Nombre de chambres", min_value=1, max_value=10, step=1)
sdb = st.number_input("Nombre de salles de bain", min_value=1, max_value=10, step=1)
age = st.number_input("Âge de la maison", min_value=0, max_value=200, step=1)

# Bouton prédire
if st.button("Prédire"):
    data = np.array([[surface, chambres, sdb, age]])
    prediction = model.predict(data)
    st.success(f"Prix estimé : {prediction[0]:,.2f} €")
