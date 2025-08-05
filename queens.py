# N Queen Problem
# Given an integer N, place N queens on an N x N chessboard such that no two queens threaten each other.
# A queen can attack another queen if they are in the same row, column, or diagonal
# This implementation uses backtracking to find a solution.

N=4

def isSafe(board, row, col):
    # Check this row on left side
    for i in range(col):
        if board[row][i] == 1:
            return False
    
    # Check upper diagonal on left side
    for i,j in zip(range(row,-1,-1), range(col,-1,-1)):
        if board[i][j] == 1:
            return False
    
    # Check lower diagonal on left side
    for i,j in zip(range(row,N,1), range(col,-1,-1)):
        if board[i][j] == 1:
            return False

    return True


def solve_queens_util(sol, col):
    #if no more queens - we are done
    if col >= 4:
        return True
    else:
        #try and put the queen on the board, starting from the first row in col
        #and going until the end. If its unsafe, backtrack.
        for row in range(N):
            if isSafe(sol, row, col):  #check and see if I can put the queen down
                sol[row][col] = 1    #put queen down in sol
                if solve_queens_util(sol, col+1):
                    return True
                sol[row][col] = 0  #backtrack
        
        return False

def solve_queens():
    """input is number of queens, return a grid of where to put them"""
    
    #setup the solution grid
    sol = [[0 for i in range(N)] for j in range(N)]
    
    #start placing queens and return the final board
    solve_queens_util(sol, 0)
    
    print_sol(sol)
    
    return sol

def print_sol(sol):
    for row in sol:
        print(row)
    print("---")
    

expected_grid = [[0, 0, 1, 0],
                 [1, 0, 0, 0],
                 [0, 0, 0, 1],
                 [0, 1, 0, 0]]
print(solve_queens()) == expected_grid

