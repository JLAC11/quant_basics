# %%

from typing import Callable

import numpy as np
import scipy.stats as stats


class HawkesProcess:
    def __init__(self, mu: float, phi: Callable[[float], float]):
        self.mu = mu
        self.phi = phi

    def event_rate(self, t: float, events: list[float]) -> float:
        return self.mu + np.sum([self.phi(t - t_i) for t_i in events])

    def simulate(self, T: float) -> list[float]:
        events: list[float] = [0.0]  # Start with an initial event at time 0
        t = 0.0
        while t < T:
            lambda_t = self.event_rate(t, events)
            if lambda_t <= 0:
                break
            inter_arrival_time = np.random.exponential(1 / lambda_t)
            t += inter_arrival_time
            if t < T:
                events.append(t)
        return events


print(
    HawkesProcess(
        mu=0.8, phi=lambda x: 0.8 * stats.norm.pdf(x, loc=0, scale=1)
    ).simulate(10)
)

# %%
import matplotlib.pyplot as plt

x = HawkesProcess(
    mu=0.05, phi=lambda x: 2 * stats.norm.pdf(x, loc=-1, scale=1)
).simulate(50)
plt.plot(
    x,
    range(len(x)),
)


# %%
def phi(x: float) -> float:
    return 0.4 * stats.norm.pdf(x, loc=0, scale=1) + 0.01 * np.random.exponential(
        scale=2.0
    )


x = HawkesProcess(mu=0.05, phi=phi).simulate(100)
plt.plot(
    x,
    range(len(x)),
)

# %%
