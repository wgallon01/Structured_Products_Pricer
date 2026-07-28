import pandas as pd
import datetime
import numpy as np


class MonteCarlo:
    def __init__(self, 
                 nb_simulations:int,
                 vol:float,
                 maturity:int,
                 ticker:str,
                 free_rate : int
                 ):
        if nb_simulations <= 0 or vol <=0 or maturity <=0 or free_rate <= 0:
            raise ValueError("Une des variables est négative")
        if ticker == "":
            raise ValueError("Aucun ticker entré")
        
        self.nb_simulations = nb_simulations
        self.vol = vol # Il faut modéliser la vol
        self.maturity = maturity
        ticker = tickers # Prix de cloture, doit récupérer la data dl dans spot_provider.py
        self.free_rate = free_rate # Rendement minimum exigé

    # Simule le prix du SJ
    def Simulation(self):
        random_value = np.random.normal(
            loc=0,
            scale=1,
            size = self.nb_simulations
        )
        final_prices = self.spot * np.exp(
            (self.free_rate - 0.5 * self.vol**2)
            * self.maturity
            + self.vol
            * np.sqrt(self.maturity)
            * random_value
        )
        return final_prices

    def prix_call(self):
        return prix_option

    def prix_put(self):
        return prix_option



