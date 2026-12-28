maze = [
    [5, '/', 8, '+', 8, '-'],
    ['+', 5, '-', 3, '/', 3],
    [4, '*', 9, '-', 4, '/'],
    ['-', 9, '*', 2, '*', 8],
    [6, '/', 6, '/', 4, '+'],
    ['*', 8, '*', 1, '-', 3]
]

moves = [[-1, 0], [0, 1], [1, 0], [0, -1]]


def isvalid(x, y, row, col):
    return 0 <= x < row and 0 <= y < col


def dfs(maze, x, y, expression, visited):
    row = len(maze)
    col = len(maze[0])

    # END reached
    if (x, y) == (row - 1, col - 1):
        print(expression)
        return

    for a, b in moves:
        newx = x + a
        newy = y + b

        if isvalid(newx, newy, row, col):

            if (newx, newy) not in visited:

                ele = maze[newx][newy]

                visited.add((newx, newy))

                dfs(maze, newx, newy, expression + str(ele), visited)

                visited.remove((newx, newy))


def mathmaze(maze):
    visited = {(0, 0)}

    expression = str(maze[0][0])

    dfs(maze, 0, 0, expression, visited)


mathmaze(maze)