from collections import deque

maze = [
    [5, '/', 8, '+', 8, '-'],
    ['+', 5, '-', 3, '/', 3],
    [4, '*', 9, '-', 4, '/'],
    ['-', 9, '*', 2, '*', 8],
    [6, '/', 6, '/', 4, '+'],
    ['*', 8, '*', 1, '-', 3]
]

target = 15

moves = [[-1, 0], [0, 1], [1, 0], [0, -1]]  # U, R, D, L


def isvalid(x, y, row, col):
    return 0 <= x < row and 0 <= y < col


def mathmaze(maze):
    row = len(maze)
    col = len(maze[0])

    q = deque()

    # x, y, expression, visited
    q.append((0, 0, str(maze[0][0]), {(0, 0)}))

    while q:
        x, y, expression, visited = q.popleft()

        # Check END
        if (x, y) == (row - 1, col - 1):
            if eval(expression) == target:
                print("Expression:", expression)
                print("Result:", eval(expression))
                return

            continue

        for a, b in moves:
            newx = x + a
            newy = y + b

            if isvalid(newx, newy, row, col):

                if (newx, newy) not in visited:

                    ele = maze[newx][newy]

                    newexpression = expression + str(ele)

                    newvisited = visited.copy()
                    newvisited.add((newx, newy))

                    q.append((newx, newy, newexpression, newvisited))

    print("No valid path found")


mathmaze(maze)