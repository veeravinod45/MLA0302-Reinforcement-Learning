
import numpy as np

grid = [
    ['S', '.', 'I'],
    ['.', '#', '.'],
    ['.', '.', 'G']
]

V = np.zeros((3, 3))
gamma = 0.9

actions = {
    'U': (-1, 0),
    'D': (1, 0),
    'L': (0, -1),
    'R': (0, 1)
}

policy = ['D', 'R', 'D', 'D', 'R', 'D', 'R']

states = [(0,0), (0,1), (0,2),
          (1,0), (1,2), (2,0), (2,1)]

# Policy Evaluation
for _ in range(100):
    new_V = V.copy()

    for i, (r, c) in enumerate(states):
        a = policy[i]
        dr, dc = actions[a]
        nr, nc = r + dr, c + dc

        if not (0 <= nr < 3 and 0 <= nc < 3):
            reward = -2
            nr, nc = r, c
        elif grid[nr][nc] == '#':
            reward = -2
            nr, nc = r, c
        elif grid[nr][nc] == 'G':
            reward = 5
            nr, nc = 2, 2
        elif grid[nr][nc] == 'I':
            reward = 2
        else:
            reward = 0

        new_V[r, c] = reward + gamma * V[nr, nc]

    V = new_V

print("Value Function:")
print(np.round(V, 2))
