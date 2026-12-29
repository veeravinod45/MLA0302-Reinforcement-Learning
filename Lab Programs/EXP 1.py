
import random

grid = [
    ['R', '.', 'D', '.', '.'],
    ['.', '#', '.', '.', '.'],
    ['.', '.', '#', 'D', '.'],
    ['.', 'D', '.', '#', '.'],
    ['.', '.', '.', 'D', '.']
]

r, c = 0, 0
actions = [(-1,0), (1,0), (0,-1), (0,1)]
reward = 0

for step in range(50):
    dr, dc = random.choice(actions)
    nr, nc = r + dr, c + dc

    if 0 <= nr < 5 and 0 <= nc < 5:
        if grid[nr][nc] == '#':
            reward -= 1
        else:
            r, c = nr, nc
            if grid[r][c] == 'D':
                reward += 1
                grid[r][c] = 'C'

    print("Robot Position:", (r, c))

    if all('D' not in row for row in grid):
        break

print("Total Reward:", reward)
print("Final Grid:")
for row in grid:
    print(row)
