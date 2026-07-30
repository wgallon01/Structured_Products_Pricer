from functools import cache

import numpy as np
import pandas as pd
import yfinance as yf
from scipy.interpolate import LinearNDInterpolator


class VolSurfaceProvider:
    def __init__(self, spot_provider, option_type="call"):
        self.spot_provider = spot_provider
        self.ticker = spot_provider.tickers[0]
        self.pricing_date = pd.Timestamp(spot_provider.pricing_date)
        self.option_type = option_type
        self.surface = None
        self._interpolator = None

    @staticmethod
    @cache
    def _fetch_chain(ticker, option_type):
        yf_ticker = yf.Ticker(ticker)
        chains = []
        for expiry in yf_ticker.options:
            chain = yf_ticker.option_chain(expiry)
            df = chain.calls if option_type == "call" else chain.puts
            df = df[["strike", "impliedVolatility"]].copy()
            df["expiration"] = pd.Timestamp(expiry)
            chains.append(df)
        return pd.concat(chains, ignore_index=True)

    def build_surface(self):
        df = self._fetch_chain(self.ticker, self.option_type).rename(columns={"impliedVolatility": "iv"})
        df["maturity"] = (df["expiration"] - self.pricing_date).dt.days / 365
        df = df[(df["maturity"] > 0) & df["iv"].notna() & (df["iv"] > 0)]

        self.surface = df.reset_index(drop=True)
        self._interpolator = LinearNDInterpolator(
            self.surface[["strike", "maturity"]].values, self.surface["iv"].values
        )
        return self.surface

    def get_vol(self, strike, maturity):
        if self._interpolator is None:
            self.build_surface()

        vol = self._interpolator(strike, maturity)
        if np.isnan(vol):
            raise ValueError(f"({strike}, {maturity}) est hors de l'enveloppe convexe de la surface")
        return float(vol)


if __name__ == "__main__":
    from spot_provider import SpotProvider

    spot = SpotProvider("AAPL", pricing_date="2026-07-30", start_date="2026-01-01", end_date="2026-07-30")
    vol_surface = VolSurfaceProvider(spot)

    surface = vol_surface.build_surface()
    print(surface)