from datetime import timedelta
from functools import lru_cache

import pandas as pd
import yfinance as yf


class SpotProvider:
    def __init__(self, tickers, pricing_date, start_date, end_date):
        self.tickers = [tickers] if isinstance(tickers, str) else list(tickers)
        self.pricing_date = pricing_date
        self.start_date = start_date
        self.end_date = end_date

    @staticmethod #permet de mettre en cache les tickers et leurs sport independemment de l'init
    @lru_cache(maxsize=None)
    def _download(tickers, start, end):
        return yf.download(list(tickers), start=start, end=end)['Close']

    def get_history(self):
        return self._download(tuple(self.tickers), self.start_date, self.end_date)

    def get_spot_value(self):
        end = pd.Timestamp(self.pricing_date) + timedelta(days=1)
        data = self._download(tuple(self.tickers), self.pricing_date, end)
        self.spot_values = data.iloc[0].to_dict()
        return self.spot_values

    def compute_hist_vol(self):  # Check la vol historique si c'est 3m, 1m, 6m ect...
        returns = self.get_history().pct_change()
        self.hist_vol = (returns.std() * (252 ** 0.5)).to_dict()
        return self.hist_vol