
import numpy as np

n = 5000
trials = 3000
numbers = np.arange(0, 100.1, 0.1)
wins = np.zeros(len(numbers))

for i in range(trials):
    p = np.random.uniform(0.05, 0.10)
    depth = np.random.uniform(2, 4)

    k = np.random.poisson(depth, n - 1)
    x = 50 * (2/3)**k

    x = x + np.random.normal(0, 3, n - 1)
    x = np.clip(x, 0, 99.99)
    x[np.random.random(n - 1) < p] = 100

    x.sort()

    target = (x.sum() + numbers) / n * 2/3
    d = abs(numbers - target)

    left = np.searchsorted(x, target - d, side="right")
    right = np.searchsorted(x, target + d, side="left")

    close = right - left < n * 0.25

    hundreds = sum(x == 100) + (numbers == 100)
    higher = n - 1 - np.searchsorted(x, numbers, side="right")

    top = (higher < n * 0.02) & (hundreds <= n * 0.02)

    wins += close | top

best = np.argmax(wins)

print("Best number:", round(numbers[best], 2))
print("Probability:", wins[best] / trials)
