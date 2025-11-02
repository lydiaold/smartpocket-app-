import streamlit as st
import pandas as pd
import math

st.set_page_config(page_title="SmartPocket", layout="wide")

# ------------------ état : on garde juste les dépenses ------------------
if "depenses" not in st.session_state or not isinstance(st.session_state.depenses, list):
    st.session_state.depenses = []

st.title("SmartPocket")

# 2 onglets
tab_budget, tab_objectif = st.tabs(["Budget du mois", "Objectif d'achat"])

# ======================================================================
# ONGLET 1 : BUDGET
# ======================================================================
with tab_budget:
    st.header("1. Mes revenus du mois")

    col1, col2 = st.columns(2)
    with col1:
        argent_parents = st.number_input(
            "Argent donné par les parents (€)",
            min_value=0.0,
            step=5.0,
            value=150.0,
        )
    with col2:
        argent_moi = st.number_input(
            "Argent que j'ai gagné moi-même (€)",
            min_value=0.0,
            step=5.0,
            value=200.0,
        )

    # >>> budget recalculé à chaque tour <<<
    budget_du_mois = float(argent_parents) + float(argent_moi)
    st.success(f"Budget du mois : {budget_du_mois:.2f} €")

    st.divider()

    # ------------------ ajout d'une dépense ------------------
    st.header("2. J'ajoute une dépense")

    c1, c2 = st.columns(2)
    with c1:
        categorie = st.selectbox(
            "Catégorie",
            ["Sorties", "Abonnements", "Autre"],
        )
    with c2:
        montant_dep = st.number_input(
            "Montant de la dépense (€)",
            min_value=0.0,
            step=1.0,
            value=0.0,
        )

    description = st.text_input(
        "Description (facultatif)",
        placeholder="ciné, Netflix, resto...",
    )

    b1, b2, b3 = st.columns(3)

    # ajouter
    if b1.button("Ajouter cette dépense"):
        if montant_dep > 0:
            # on crée une nouvelle liste -> Streamlit voit le changement
            st.session_state.depenses = st.session_state.depenses + [
                {
                    "categorie": categorie,
                    "description": description,
                    "montant": float(montant_dep),
                }
            ]
        else:
            st.warning("Le montant doit être supérieur à 0 €.")

    # supprimer dernière
    if b2.button("Supprimer la dernière dépense"):
        if st.session_state.depenses:
            st.session_state.depenses = st.session_state.depenses[:-1]

    # reset
    if b3.button("Réinitialiser les dépenses"):
        st.session_state.depenses = []

    st.divider()

    # ------------------ calculs ------------------
    st.header("3. Où est passé mon argent ?")

    # on recalcule TOUT à partir de la liste
    total_sorties = 0.0
    total_abos = 0.0
    total_autre = 0.0

    for dep in st.session_state.depenses:
        try:
            montant = float(dep.get("montant", 0))
        except:
            montant = 0.0

        cat = dep.get("categorie", "Autre")

        if cat == "Sorties":
            total_sorties += montant
        elif cat == "Abonnements":
            total_abos += montant
        else:
            total_autre += montant

    # total général
    depenses_totales = total_sorties + total_abos + total_autre

    # reste = budget du haut – dépenses calculées
    reste_a_depenser = budget_du_mois - depenses_totales

    cA, cB, cC = st.columns(3)
    cA.metric("Dépenses totales", f"{depenses_totales:.2f} €")
    cB.metric("Reste à dépenser", f"{reste_a_depenser:.2f} €")
    cC.metric("Revenu total (budget)", f"{budget_du_mois:.2f} €")

    st.write(f"Sorties : {total_sorties:.2f} €")
    st.write(f"Abonnements : {total_abos:.2f} €")
    st.write(f"Autre : {total_autre:.2f} €")

    # tableau
    if st.session_state.depenses:
        df = pd.DataFrame(st.session_state.depenses)
        st.subheader("Historique des dépenses")
        st.dataframe(df)
    else:
        st.info("Aucune dépense pour le moment.")

    # on sauvegarde juste ces 2 nombres pour l'autre onglet
    st.session_state["dernier_budget"] = budget_du_mois
    st.session_state["dernieres_depenses_totales"] = depenses_totales

# ======================================================================
# ONGLET 2 : OBJECTIF
# ======================================================================
with tab_objectif:
    st.header("Objectif d'achat")

    prix_objet = st.number_input(
        "Prix de l'objet que je veux acheter (€)",
        min_value=0.0,
        step=10.0,
        value=500.0,
    )

    # on reprend ce qui a été calculé dans l'autre onglet
    budget_dispo = float(st.session_state.get("dernier_budget", 0.0))
    depenses_totales = float(st.session_state.get("dernieres_depenses_totales", 0.0))
    reste_mensuel = budget_dispo - depenses_totales
    if reste_mensuel < 0:
        reste_mensuel = 0.0

    montant_epargne = st.number_input(
        "Ce que je peux mettre de côté chaque mois (€)",
        min_value=0.0,
        step=5.0,
        value=float(reste_mensuel) if reste_mensuel > 0 else 50.0,
    )

    if montant_epargne == 0:
        st.warning("Mets au moins un petit montant.")
    else:
        mois = math.ceil(prix_objet / montant_epargne)
        jours = mois * 30
        st.write(f"Tu pourras l'acheter dans environ {mois} mois.")
        st.write(f"Ça fait environ {jours} jours.")

    st.divider()
    st.subheader("Rappel de ton mois")
    st.write(f"Budget du mois : {budget_dispo:.2f} €")
    st.write(f"Dépenses totales : {depenses_totales:.2f} €")
    st.write(f"Reste : {(budget_dispo - depenses_totales):.2f} €")
