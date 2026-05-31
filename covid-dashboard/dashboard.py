import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.graph_objects as go

import traitement
from recuperation_donnees import FICHIER_LOCAL

donnees = traitement.charger_donnees(FICHIER_LOCAL)
departements = traitement.liste_departements(donnees)

CHOIX_FRANCE = "FRANCE"

couleurs = {
    "hospitalises": "#1f77b4",
    "reanimation": "#d62728",
    "retours_domicile": "#2ca02c",
    "deces": "#7f7f7f",
}

libelles = {
    "hospitalises": "Hospitalisations",
    "reanimation": "Reanimations",
    "retours_domicile": "Retours a domicile",
    "deces": "Deces cumules",
}


def construire_figure(serie, nom_zone):
    figure = go.Figure()
    for indicateur in traitement.INDICATEURS:
        figure.add_trace(go.Scatter(
            x=serie["date"],
            y=serie[indicateur],
            mode="lines",
            name=libelles[indicateur],
            line=dict(color=couleurs[indicateur]),
        ))

    figure.update_layout(
        title="Evolution du COVID-19 - " + nom_zone,
        xaxis_title="Date",
        yaxis_title="Nombre de personnes",
        hovermode="x unified",
        template="plotly_white",
    )
    return figure


def carte_chiffre(titre, valeur, couleur):
    return html.Div([
        html.Div(titre, style={"fontSize": "16px", "color": "#555"}),
        html.Div(f"{valeur:,}".replace(",", " "),
                 style={"fontSize": "30px", "fontWeight": "bold", "color": couleur}),
    ], style={
        "padding": "20px",
        "backgroundColor": "white",
        "borderRadius": "10px",
        "boxShadow": "0 1px 4px rgba(0,0,0,0.1)",
        "textAlign": "center",
        "flex": "1",
        "margin": "0 10px",
    })


application = dash.Dash(__name__)
application.title = "Tableau de bord COVID-19 France"

options_menu = [{"label": "France entiere", "value": CHOIX_FRANCE}]
options_menu += [{"label": "Departement " + code, "value": code} for code in departements]

application.layout = html.Div([
    html.H1("Tableau de bord COVID-19 en France",
            style={"textAlign": "center", "color": "#222"}),
    html.P("Donnees hospitalieres de Sante Publique France (data.gouv.fr)",
           style={"textAlign": "center", "color": "#777"}),

    html.Div([
        html.Label("Choisir une zone :", style={"fontWeight": "bold"}),
        dcc.Dropdown(
            id="menu-zone",
            options=options_menu,
            value=CHOIX_FRANCE,
            clearable=False,
            style={"width": "320px"},
        ),
    ], style={"width": "320px", "margin": "20px auto"}),

    html.Div(id="cartes-chiffres",
             style={"display": "flex", "maxWidth": "800px", "margin": "20px auto"}),

    dcc.Graph(id="graphique-evolution"),
], style={"fontFamily": "Arial, sans-serif", "backgroundColor": "#f4f5f7",
          "padding": "30px", "minHeight": "100vh"})


@application.callback(
    [Output("graphique-evolution", "figure"),
     Output("cartes-chiffres", "children")],
    [Input("menu-zone", "value")],
)
def actualiser_affichage(zone_choisie):
    if zone_choisie == CHOIX_FRANCE:
        serie = traitement.evolution_nationale(donnees)
        nom_zone = "France entiere"
    else:
        serie = traitement.evolution_departement(donnees, zone_choisie)
        nom_zone = "Departement " + zone_choisie

    figure = construire_figure(serie, nom_zone)
    cles = traitement.chiffres_cles(serie)

    cartes = [
        carte_chiffre("Hospitalises", cles["hospitalises"], couleurs["hospitalises"]),
        carte_chiffre("En reanimation", cles["reanimation"], couleurs["reanimation"]),
        carte_chiffre("Deces cumules", cles["deces"], couleurs["deces"]),
    ]
    return figure, cartes


if __name__ == "__main__":
    application.run(debug=True)
