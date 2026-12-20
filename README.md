# Projet opérations et logistique des épices au radis 🥪

Ce projet reprend quelques notions du cours **GSO-1000 — Opérations et logistique** de l'Université Laval (automne 2026).

Base du cours : `GSO_1000 (1).pdf` et `GSO-notes (1).tex` dans le dossier Downloads.

## Notions reprises du cours

- **Opérations** : transformation de ressources au moyen de méthodes et de moyens matériels, financiers et humains.
- **Logistique** : déplacement des produits et gestion des informations associées.
- **Demande indépendante** : demande externe prévue à partir de données historiques.
- **Demande dépendante** : demande calculée à partir de la nomenclature du produit.
- **Lissage exponentiel simple** pour prévoir la demande des épices.
- **Mesures d'erreur** : EM, EMA, EQM, PEAM et précision des prévisions.
- **QEC** : quantité économique à commander et coûts de gestion des stocks.
- **Point de commande** : délai d'approvisionnement, taux de demande et stock de sécurité.
- **Planification des opérations** : suivi du stock avec `S_i = S_(i-1) + Prod_i - D_i`.

## Exemple inclus

- Poivre : demande annuelle de **1 000 tonnes**.
- Coût de commande : **200 $**.
- Coût d'achat : **5 000 $/tonne**.
- Taux annuel de possession : **20 %**.
- Demande hebdomadaire des épices pendant la session à Laval : `[80, 95, 90, 120, 110, 130, 125, 140]` tonnes.
- Coefficient de lissage exponentiel : **alpha = 0,3**.

## Formules utilisées

```text
Ce = I × Ca
QEC = racine(2 × Cc × DT / Ce)
N = DT / QEC
```

```text
P_t = P_(t-1) + alpha × (R_(t-1) - P_(t-1))
```

```text
PC = d × u + SS
S_i = S_(i-1) + Prod_i - D_i
```

## Pour "exécuter le projet"

```bash
py operations_epices_radis.py
```

Le script affiche la QEC du poivre, les prévisions de demande des épices à Laval, le point de commande et le suivi du stock.
