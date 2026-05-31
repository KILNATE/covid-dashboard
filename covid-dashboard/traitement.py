import pandas as pd

INDICATEURS = ["hospitalises", "reanimation", "retours_domicile", "deces"]

CORRESPONDANCE_COLONNES = {
    "dep": "departement",
    "jour": "date",
    "hosp": "hospitalises",
    "rea": "reanimation",
    "rad": "retours_domicile",
    "dc": "deces",
}


def charger_donnees(chemin):
    brut = pd.read_csv(chemin, sep=";", dtype={"dep": str})
    brut = brut.rename(columns=CORRESPONDANCE_COLONNES)
    brut["date"] = pd.to_datetime(brut["date"], errors="coerce")
    brut = brut.dropna(subset=["date"])

    for indicateur in INDICATEURS:
        brut[indicateur] = pd.to_numeric(brut[indicateur], errors="coerce").fillna(0)

    return brut


def garder_total(donnees):
    return donnees[donnees["sexe"] == 0]


def evolution_nationale(donnees):
    total = garder_total(donnees)
    parjour = total.groupby("date")[INDICATEURS].sum()
    return parjour.reset_index()


def evolution_departement(donnees, code_departement):
    total = garder_total(donnees)
    zone = total[total["departement"] == code_departement]
    parjour = zone.groupby("date")[INDICATEURS].sum()
    return parjour.reset_index()


def liste_departements(donnees):
    codes = donnees["departement"].dropna().unique().tolist()
    return sorted(codes)


def chiffres_cles(serie):
    if serie.empty:
        return {"hospitalises": 0, "reanimation": 0, "deces": 0}

    derniere_ligne = serie.iloc[-1]
    return {
        "hospitalises": int(derniere_ligne["hospitalises"]),
        "reanimation": int(derniere_ligne["reanimation"]),
        "deces": int(derniere_ligne["deces"]),
    }
