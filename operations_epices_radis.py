# -*- coding: utf-8 -*-
"""Version simple : offre exponentielle et QEC de 10 tonnes."""

QEC = 10  # tonnes par commande


def offre_exponentielle(offre_initiale, taux_croissance, nombre_annees):
    """Calcule l'offre avec une croissance exponentielle."""
    if offre_initiale < 0 or taux_croissance < 0 or nombre_annees < 0:
        raise ValueError("Les valeurs doivent être positives.")

    return [
        offre_initiale * (1 + taux_croissance) ** annee
        for annee in range(nombre_annees + 1)
    ]


def main():
    print("Offre exponentielle des épices au radis")
    for annee, quantite in enumerate(offre_exponentielle(100, 0.10, 5)):
        print(f"Année {annee} : {quantite:.2f} tonnes")

    print(f"\nQuantité économique à commander (QEC) : {QEC} tonnes")


if __name__ == "__main__":
    main()
