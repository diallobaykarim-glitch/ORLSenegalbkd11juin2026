Parfait ! 🎉

Votre dashboard tourne maintenant sur :

```text
http://localhost:8502
```

L'étape suivante est effectivement de préparer un beau README puis pousser sur GitHub.

Le dépôt semble être :

[ORLSenegalbkd11juin2026 GitHub Repository](https://github.com/diallobaykarim-glitch/ORLSenegalbkd11juin2026?utm_source=chatgpt.com)

Voici un README que vous pouvez copier dans `README.md`.

# 🏥 ORL Sénégal Dashboard

Dashboard interactif dédié à l'analyse de l'offre de formation universitaire et des structures de soins ORL au Sénégal.

## Objectifs

* Recenser les universités proposant des formations médicales
* Identifier les universités proposant un DES ORL
* Cartographier les structures de soins ORL
* Analyser la répartition des praticiens ORL
* Fournir des statistiques actualisées via un dashboard interactif

---

## Technologies utilisées

* Python
* Streamlit
* Pandas
* Plotly

---

## Structure du projet

```text
ORLSenegalbkd11juin2026/
│
├── data/
│   ├── universites.csv
│   └── soins.csv
│
├── dashboard.py
├── requirements.txt
├── README.md
│
└── .gitignore
```

---

## Installation

Cloner le dépôt :

```bash
git clone https://github.com/diallobaykarim-glitch/ORLSenegalbkd11juin2026.git
```

Entrer dans le dossier :

```bash
cd ORLSenegalbkd11juin2026
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

---

## Lancement

Port par défaut :

```bash
streamlit run dashboard.py
```

Si le port 8501 est occupé :

```bash
streamlit run dashboard.py --server.port 8502
```

---

## Fonctionnalités

* KPI Universités
* KPI DES ORL
* KPI Centres ORL
* KPI Nombre de praticiens
* Graphiques interactifs
* Répartition Public / Privé
* Répartition géographique
* Tableaux interactifs

---

## Données

### Universités

* UCAD
* UIBT
* UAS
* UGB
* UAD
* EIN
* EU
* IPFORMED
* USS
* HB

### Structures ORL

Centres publics et privés répartis dans plusieurs régions du Sénégal.

---

## Auteur

Baykarim Diallo

Projet ORL Sénégal — 2026.

Ensuite, dans PowerShell :

```powershell
cd C:\Users\UTILISATEUR\Documents\ORLSénégalbkd11juin2026

git status
git add .
git commit -m "Ajout dashboard Streamlit ORL Senegal"
git push origin main
```

Si Git vous renvoie une erreur (branche `master`, authentification GitHub, conflit de commit, etc.), copiez-collez simplement le message complet et je vous donnerai la commande exacte à exécuter.
