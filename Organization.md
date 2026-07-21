Pipeline pour le modèle sur produit equity : 

- Inferface avec le choix du modèle : 
    . Heston vol locale x Monte Carlo
        . Tout les paramètres du modèle

- Choix du type de produit :
    . Autocall / Phoenix / Athena
    . Reverse Convertible
    . Twin-Win / capital protégé

- Choix des paramètres généraux : 
    . Sous-jacent(s) : Single stock, single index, panier ect...
    . Barrière AC (si autocall)
    . Barrière de coupon (si besoin)
    . Maturité et date de rappel (attention concordance avec les jours ouvrés)
    . Format (Swap / Note)

- Choix des données de marché :
    . Date de valorisation (pricing date)
    . Mode de vol : Smile de marché (récupéré auto) / Paramètres Heston saisis manuellement
    . Devise du produit (si sous-jacent étranger, cas quanto)

- Choix de la fréquence d'observation :
    . Continue / Discrète (daily, monthly, quarterly)

- Choix des outputs :
    . Prix uniquement / Prix + Grecques (Delta, Gamma, Vega, Theta, Rho)
    . Nombre de simulations Monte Carlo (arbitrage précision / vitesse)