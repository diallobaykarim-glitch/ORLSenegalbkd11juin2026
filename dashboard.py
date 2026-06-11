import streamlit as st
import pandas as pd
import plotly.express as px

# ==================================================
# CONFIGURATION PAGE
# ==================================================

st.set_page_config(
    page_title="Dashboard ORL Sénégal",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Dashboard ORL Sénégal")

# ==================================================
# CHARGEMENT DONNEES
# ==================================================

try:
    universites = pd.read_csv(
        "data/universites.csv",
        sep=";"
    )

    soins = pd.read_csv(
        "data/soins.csv",
        sep=";"
    )

except Exception as e:
    st.error(f"Erreur lecture fichiers : {e}")
    st.stop()

# Nettoyage noms colonnes

universites.columns = universites.columns.str.strip()
soins.columns = soins.columns.str.strip()

# Nettoyage chaînes

universites = universites.apply(
    lambda col: col.str.strip() if col.dtype == "object" else col
)

soins = soins.apply(
    lambda col: col.str.strip() if col.dtype == "object" else col
)

# ==================================================
# DEBUG (à supprimer plus tard)
# ==================================================

with st.expander("Colonnes détectées"):
    st.write("Universités :", list(universites.columns))
    st.write("Soins :", list(soins.columns))

# ==================================================
# KPI
# ==================================================

nb_universites = len(universites)

if "DESORL" in universites.columns:
    nb_des = len(
        universites[
            universites["DESORL"]
            .astype(str)
            .str.lower()
            == "oui"
        ]
    )
else:
    nb_des = 0

nb_centres = len(soins)

if "praticiens" in soins.columns:
    soins["praticiens"] = pd.to_numeric(
        soins["praticiens"],
        errors="coerce"
    ).fillna(0)

    nb_praticiens = int(
        soins["praticiens"].sum()
    )
else:
    nb_praticiens = 0

c1, c2, c3, c4 = st.columns(4)

c1.metric("Universités", nb_universites)
c2.metric("DES ORL", nb_des)
c3.metric("Centres", nb_centres)
c4.metric("Praticiens ORL", nb_praticiens)

st.divider()

# ==================================================
# GRAPHIQUE PUBLIC / PRIVE
# ==================================================

if "REGIME" in soins.columns:

    regime_counts = (
        soins["REGIME"]
        .value_counts()
        .reset_index()
    )

    regime_counts.columns = [
        "REGIME",
        "Nombre"
    ]

    fig1 = px.pie(
        regime_counts,
        names="REGIME",
        values="Nombre",
        title="Répartition Public / Privé"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

# ==================================================
# PRATICIENS PAR REGION
# ==================================================

if (
    "LOCALISATION" in soins.columns
    and
    "praticiens" in soins.columns
):

    praticiens_region = (
        soins.groupby(
            "LOCALISATION"
        )["praticiens"]
        .sum()
        .reset_index()
        .sort_values(
            by="praticiens",
            ascending=False
        )
    )

    fig2 = px.bar(
        praticiens_region,
        x="LOCALISATION",
        y="praticiens",
        title="Praticiens ORL par localisation"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# ==================================================
# UNIVERSITES AVEC DES
# ==================================================

st.subheader("Universités proposant un DES ORL")

if "DESORL" in universites.columns:

    des = universites[
        universites["DESORL"]
        .astype(str)
        .str.lower()
        == "oui"
    ]

    st.dataframe(
        des,
        use_container_width=True
    )

# ==================================================
# TABLEAUX
# ==================================================

st.subheader("Centres ORL")

st.dataframe(
    soins,
    use_container_width=True
)

st.subheader("Universités")

st.dataframe(
    universites,
    use_container_width=True
)

# ==================================================
# STATISTIQUES
# ==================================================

st.subheader("Résumé")

st.write(
    f"Nombre total de praticiens ORL : {nb_praticiens}"
)

st.write(
    f"Nombre total de centres : {nb_centres}"
)

st.write(
    f"Nombre total d'universités : {nb_universites}"
)