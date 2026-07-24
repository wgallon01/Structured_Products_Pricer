import numpy as np
from scipy.stats import norm


class BSpricer:
    def __init__(self, S, K, T, r, vol):
        self.S = S
        self.K = K
        self.T = T
        self.r = r
        self.vol = vol

    @property #note pour Théo : @propriety sert à définir comme un attribut
    def d1(self):
        return (np.log(self.S / self.K) + (self.r + self.vol ** 2 / 2) * self.T) / (self.vol * np.sqrt(self.T))

    @property
    def d2(self):
        return self.d1 - self.vol * np.sqrt(self.T)

    def price(self, option_type="call"):
        if option_type == "call":
            return self.S * norm.cdf(self.d1) - self.K * np.exp(-self.r * self.T) * norm.cdf(self.d2)
        elif option_type == "put":
            return self.K * np.exp(-self.r * self.T) * norm.cdf(-self.d2) - self.S * norm.cdf(-self.d1)
        raise ValueError(f"option_type must be call or put")

    def delta(self, option_type="call"):
        if option_type == "call":
            return norm.cdf(self.d1)
        elif option_type == "put":
            return norm.cdf(self.d1) - 1
        raise ValueError(f"option_type must be call or put")

    def gamma(self):
        return norm.pdf(self.d1) / (self.S * self.vol * np.sqrt(self.T))

    def vega(self):
        return self.S * norm.pdf(self.d1) * np.sqrt(self.T)

    def theta(self, option_type="call"):
        common = -self.S * norm.pdf(self.d1) * self.vol / (2 * np.sqrt(self.T))
        if option_type == "call":
            return common - self.r * self.K * np.exp(-self.r * self.T) * norm.cdf(self.d2)
        elif option_type == "put":
            return common + self.r * self.K * np.exp(-self.r * self.T) * norm.cdf(-self.d2)
        raise ValueError(f"option_type must be call or put")

    def rho(self, option_type="call"):
        if option_type == "call":
            return self.K * self.T * np.exp(-self.r * self.T) * norm.cdf(self.d2)
        elif option_type == "put":
            return -self.K * self.T * np.exp(-self.r * self.T) * norm.cdf(-self.d2)
        raise ValueError(f"option_type must be call or put")