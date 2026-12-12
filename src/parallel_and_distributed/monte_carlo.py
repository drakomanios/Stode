import numpy as np
import pandas as pd
from pathlib import Path

df = pd.read_csv(Path("replay_data/btcusdt_spot_1m_2024-12.csv"))

print(df.head())

prices = df["price"]

# Calculate actual returns
returns = prices.pct_change().dropna()

true_mean = returns.mean()
true_sigma = returns.std()


def monte_carlo(iters: int, series: pd.Series) -> tuple[float, float]:
    mean = 0.0
    m2 = 0.0

    for i in range(1, iters + 1):
        randint = np.random.randint(0, series.size - 1)

        ri = series.iloc[randint]
        rii = series.iloc[randint + 1]

        r = rii / ri - 1

        # Welford's online algorithm
        delta = r - mean
        mean += delta / i
        m2 += delta * (r - mean)

    sigma = np.sqrt(m2 / (iters - 1))

    return mean, sigma


mean, sigma = monte_carlo(10_000, prices)

print(f"{true_mean=:.10f}")
print(f"{true_sigma=:.10f}")
print(f"{mean=:.10f}")
print(f"{sigma=:.10f}")