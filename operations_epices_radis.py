# -*- coding: utf-8 -*-
"""
Projet operations et logistique des epices au radis.
Base : GSO-1000 - Operations et logistique, Universite Laval, automne 2026.
"""

import math


def calculer_qec(demande_annuelle, cout_commande, cout_achat, taux_possession):
    """Calcule la quantite economique a commander (QEC)."""
    if demande_annuelle <= 0 or cout_commande <= 0 or cout_achat <= 0:
        raise ValueError("La demande et les couts doivent etre positifs.")
    if not 0 <= taux_possession <= 1:
        raise ValueError("Le taux de possession doit etre entre 0 et 1.")

    cout_stockage = taux_possession * cout_achat
    if cout_stockage == 0:
        raise ValueError("Le cout de stockage unitaire doit etre positif.")

    qec = math.sqrt(2 * cout_commande * demande_annuelle / cout_stockage)
    nombre_commandes = demande_annuelle / qec
    stock_moyen = qec / 2
    cout_commandes = cout_commande * demande_annuelle / qec
    cout_possession = cout_stockage * qec / 2
    cout_achat_total = cout_achat * demande_annuelle
    couts_totaux = cout_achat_total + cout_commandes + cout_possession

    return {
        "cout_stockage": cout_stockage,
        "qec": qec,
        "nombre_commandes": nombre_commandes,
        "stock_moyen": stock_moyen,
        "cout_commandes": cout_commandes,
        "cout_possession": cout_possession,
        "cout_achat_total": cout_achat_total,
        "couts_totaux": couts_totaux,
    }


def lissage_exponentiel(demandes, alpha, prevision_initiale=None):
    """Applique P_t = P_(t-1) + alpha * (R_(t-1) - P_(t-1))."""
    if not demandes:
        raise ValueError("La liste des demandes ne peut pas etre vide.")
    if not 0 <= alpha <= 1:
        raise ValueError("Alpha doit etre entre 0 et 1.")

    if prevision_initiale is None:
        prevision_initiale = demandes[0]

    previsions = [prevision_initiale]
    for t in range(1, len(demandes)):
        prevision = previsions[-1] + alpha * (demandes[t - 1] - previsions[-1])
        previsions.append(prevision)

    prochaine_prevision = previsions[-1] + alpha * (demandes[-1] - previsions[-1])
    return previsions, prochaine_prevision


def mesures_erreur(demandes, previsions):
    """Calcule EM, EMA, EQM, PEAM et la precision des previsions."""
    if not demandes or len(demandes) != len(previsions):
        raise ValueError("Les demandes et les previsions doivent avoir la meme taille.")

    erreurs = [reelle - prevision for reelle, prevision in zip(demandes, previsions)]
    n = len(erreurs)
    em = sum(erreurs) / n
    ema = sum(abs(erreur) for erreur in erreurs) / n
    eqm = sum(erreur ** 2 for erreur in erreurs) / n

    if any(demande == 0 for demande in demandes):
        peam = None
        precision = None
    else:
        peam = sum(
            abs(erreur) / demande
            for erreur, demande in zip(erreurs, demandes)
        ) / n * 100
        precision = 100 - peam

    return {
        "EM": em,
        "EMA": ema,
        "EQM": eqm,
        "PEAM": peam,
        "precision": precision,
    }


def point_de_commande(delai, taux_demande, stock_securite=0):
    """Calcule PC = d * u + SS ; SS = 0 pour le contexte deterministe."""
    if delai < 0 or taux_demande < 0 or stock_securite < 0:
        raise ValueError("Le delai, la demande et le stock de securite doivent etre positifs.")
    return delai * taux_demande + stock_securite


def calculer_stock_final(stock_precedent, production, demande):
    """Applique S_i = S_(i-1) + Prod_i - D_i."""
    return stock_precedent + production - demande


def main():
    print("Projet operations et logistique des epices au radis")
    print("Base : GSO-1000 - Operations et logistique, Universite Laval.\n")

    print("=== QEC : 1 000 tonnes de poivre par an ===")
    resultat = calculer_qec(
        demande_annuelle=1000,
        cout_commande=200,
        cout_achat=5000,
        taux_possession=0.20,
    )
    print(f"Cout de stockage unitaire : {resultat['cout_stockage']:.2f} $/tonne/an")
    print(f"QEC : {resultat['qec']:.2f} tonnes")
    print(f"Nombre de commandes : {resultat['nombre_commandes']:.2f} par an")
    print(f"Stock moyen : {resultat['stock_moyen']:.2f} tonnes")
    print(f"Couts de commande : {resultat['cout_commandes']:.2f} $")
    print(f"Couts de possession : {resultat['cout_possession']:.2f} $")
    print(f"Couts totaux : {resultat['couts_totaux']:.2f} $")

    print("\n=== Demande exponentielle des epices a Laval ===")
    demandes = [80, 95, 90, 120, 110, 130, 125, 140]
    alpha = 0.3
    previsions, prochaine_prevision = lissage_exponentiel(demandes, alpha)
    erreurs = mesures_erreur(demandes, previsions)

    for semaine, (demande, prevision) in enumerate(zip(demandes, previsions), start=1):
        print(
            f"Semaine {semaine} : demande reelle = {demande} t, "
            f"prevision = {prevision:.2f} t"
        )
    print(f"Prevision de la semaine suivante : {prochaine_prevision:.2f} t")
    print(f"EMA : {erreurs['EMA']:.2f} t")
    if erreurs["PEAM"] is not None:
        print(f"PEAM : {erreurs['PEAM']:.2f} %")
        print(f"Precision des previsions : {erreurs['precision']:.2f} %")

    print("\n=== Point de commande du poivre ===")
    taux_hebdomadaire = 1000 / 52
    pc = point_de_commande(
        delai=2,
        taux_demande=taux_hebdomadaire,
        stock_securite=5,
    )
    print(f"Demande moyenne : {taux_hebdomadaire:.2f} t/semaine")
    print(f"Point de commande : {pc:.2f} t (2 semaines de delai + 5 t de securite)")

    print("\n=== Suivi du stock des epices ===")
    stock_final = calculer_stock_final(
        stock_precedent=20,
        production=50,
        demande=35,
    )
    print(f"Stock final : {stock_final} t (20 + 50 - 35)")


if __name__ == "__main__":
    main()
