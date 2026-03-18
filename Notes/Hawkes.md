# Hawkes Processes

Hawkes processes are generalizations of a [Poisson process](/Notes/quick_cheatsheet#poisson-processes), where the distribution parameter $\lambda$ is allowed to vary over time according to the following equation:

$$\lambda(t)=\mu + \sum_{t_i<t}\phi(t-t_i)$$

Where:

- $\mu$: baseline event rate
- $\phi(t-t_i)$ is a triggering [kernel](/Notes/quick_cheatsheet#kernels)
