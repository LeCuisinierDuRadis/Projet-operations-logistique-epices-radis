# Projet épices au radis 🥪

Version simple : l'offre des épices au radis croît exponentiellement et la quantité économique à commander est fixée à **10 tonnes**.

## Hypothèses

- Offre initiale : **100 tonnes**.
- Croissance de l'offre : **10 % par jour**.
- QEC : **10 tonnes par commande**.

## Formule

```text
Offre(t) = 100 × (1,10)^t
QEC = 10 tonnes
```

## Pour "exécuter le projet"

```bash
py operations_epices_radis.py
```

Le script affiche l'offre des épices pendant 5 ans, puis la QEC. Pas de prévision compliquée : juste l'offre qui explose et 10 tonnes à commander.
