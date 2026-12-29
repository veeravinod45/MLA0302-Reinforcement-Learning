
import numpy as np

prices = [100, 150, 200, 250]
prob = [0.8, 0.6, 0.4, 0.2]
n = 100

# Epsilon-Greedy
def epsilon():
    revenue = 0
    for _ in range(n):
        i = np.random.randint(4) if np.random.rand() < 0.1 else 0
        revenue += prices[i] if np.random.rand() < prob[i] else 0
    return revenue

# UCB
def ucb():
    count = np.ones(4)
    reward = np.zeros(4)
    total = 0

    for t in range(n):
        i = np.argmax(reward + np.sqrt(2*np.log(t+2)/count))
        r = prices[i] if np.random.rand() < prob[i] else 0
        total += r
        count[i] += 1
        reward[i] += (r-reward[i])/count[i]

    return total

# Thompson Sampling
def thompson():
    a = np.ones(4)
    b = np.ones(4)
    total = 0

    for _ in range(n):
        i = np.argmax(np.random.beta(a, b))
        sold = np.random.rand() < prob[i]
        total += prices[i] if sold else 0
        a[i] += sold
        b[i] += not sold

    return total

print("Epsilon-Greedy:", epsilon())
print("UCB:", ucb())
print("Thompson Sampling:", thompson())
