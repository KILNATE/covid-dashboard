# Dashboard COVID-19 France

Projet data perso pour visualiser les données hospitalières COVID en France.
Les données viennent de Santé Publique France via data.gouv.fr (suivi arrêté mi-2023, mais le dataset historique est complet).

## Ce que ça fait

On télécharge les données, on les nettoie avec pandas, et on lance un dashboard web interactif avec Dash. On peut choisir un département ou regarder la France entière, et voir l'évolution des hospitalisations, réanimations, retours à domicile et décès.

## Stack

Python, pandas, Plotly, Dash

## Lancer le projet

```bash
pip install -r requirements.txt
python recuperation_donnees.py
python dashboard.py
```

Puis ouvrir http://127.0.0.1:8050/

## Structure

```
covid-dashboard/
├── recuperation_donnees.py   télécharge le CSV depuis data.gouv.fr
├── traitement.py             nettoyage et agrégation des données
├── dashboard.py              le dashboard Dash
├── requirements.txt
└── data/
```

## Source des données

[Données hospitalières COVID-19 — data.gouv.fr](https://www.data.gouv.fr/datasets/donnees-hospitalieres-relatives-a-lepidemie-de-covid-19-en-france)

![Dashboard](screenshot.png)
