import heapq

goal_state = [[1, 2, 3],
              [4, 5, 6],
              [7, 8, 0]]  

moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
def manhattan_distance(state):
    distance = 0
    for i in range(3):
        for j in range(3):
            val = state[i][j]
            if val != 0:
                x, y = divmod(val - 1, 3)
                distance += abs(x - i) + abs(y - j)
    return distance
def find_blank(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j
def get_neighbors(state):
    neighbors = []
    x, y = find_blank(state)
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_state = [row[:] for row in state]  # deep copy
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            neighbors.append(new_state)
    return neighbors
def solve_puzzle(start_state):
    open_set = []
    heapq.heappush(open_set, (0 + manhattan_distance(start_state), 0, start_state, []))
    visited = set()
    while open_set:
        f, g, current, path = heapq.heappop(open_set)
        state_tuple = tuple(map(tuple, current))
        if state_tuple in visited:
            continue
        visited.add(state_tuple)
        if current == goal_state:
            return path + [current]
        for neighbor in get_neighbors(current):
            if tuple(map(tuple, neighbor)) not in visited:
                new_path = path + [current]
                heapq.heappush(open_set, (g + 1 + manhattan_distance(neighbor), g + 1, neighbor, new_path))
def print_puzzle(state):
    for row in state:
        print(" ".join(str(val) if val != 0 else " " for val in row))
    print()
if __name__ == "__main__":
    initial_state = [[1, 2, 3],
                     [4, 0, 6],
                     [7, 5, 8]]
    print("Initial State:")
    print_puzzle(initial_state)
    solution = solve_puzzle(initial_state)
    if solution:
        print("Steps to solve the puzzle:")
        for step in solution:
            print_puzzle(step)
    else:
        print("No solution found.")
