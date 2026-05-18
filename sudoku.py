import sys; args = sys.argv[1:]
puzzles = open("puzzles.txt").read().splitlines()
#puzzles = open(args[0]).read().splitlines()
import time

def solve(puzzle, neighbors):
   variables, assignment, q_table = initialize_ds(puzzle, neighbors)  # q_table is quantity table {'1': number of value '1' occurred, ...}
   result = recursive_backtracking(assignment, variables, neighbors, q_table)
   return "".join(result) if result is not None else None

def recursive_backtracking(assignment, variables, neighbors, q_table):
   if assignment.count(".") == 0:
      return assignment
   i = min((i for i in variables if assignment[i] == '.'), key=lambda i: len(variables[i]))
   for v in sorted(variables[i], key=q_table.get, reverse=True):
      assignment[i] = v
      q_table[v] += 1
      backup = {n: variables[n].copy() for n in neighbors[i]}
      for n in neighbors[i]: 
        variables[n].discard(v)
      result = recursive_backtracking(assignment, variables, neighbors, q_table)
      if result!= None: return result
      assignment[i] = '.'
      q_table[v] -= 1
      for n in neighbors[i]:
         variables[n] = backup[n]
   return None

def sudoku_csp(n):
   rows = int(n**.5)
   cols = n//rows
   csp = []
   for i in range(n): 
      csp.append([x+n*i for x in range(n)])
   for x in range(rows): 
       for y in range(cols): 
            csp.append([csp[x*cols+i][z] for i in range(cols) for z in range(y*rows,y*rows+rows)])
   for i in range(n):
    csp.append([i+n*x for x in range(n)])
   return csp

def sudoku_neighbors(csp_table, len): # {0:[0, 1, 2, 3, 4, ...., 8, 9, 18, 27, 10, 11, 19, 20], 1:
   n = {i: set() for i in range(len)}
   for l in csp_table: 
      for i in l: 
        n[i].update(l)
        n[i].remove(i)
   return n

def initialize_ds(puzzle, neighbors):
    assignment = list(puzzle)
    variables = {i: set() for i in range(len(puzzle))}
    for i, v in enumerate(assignment):
        if v == '.':
            l = {assignment[n] for n in neighbors[i] if assignment[n] != '.'}
            variables[i] = {str(x) for x in range(1, 10)} - l
            if len(variables[i]) == 1:
                v = variables[i].pop()
                assignment[i] = v
                for n in neighbors[i]:
                  variables[n].discard(v)
    q_table = {str(i): assignment.count(str(i)) for i in range(1, 10)}
    return variables, assignment, q_table

def main():
   csp_table = [[0, 1, 2, 3, 4, 5, 6, 7, 8], [9, 10, 11, 12, 13, 14, 15, 16, 17], [18, 19, 20, 21, 22, 23, 24, 25, 26], [27, 28, 29, 30, 31, 32, 33, 34, 35], [36, 37, 38, 39, 40, 41, 42, 43, 44], [45, 46, 47, 48, 49, 50, 51, 52, 53], [54, 55, 56, 57, 58, 59, 60, 61, 62], [63, 64, 65, 66, 67, 68, 69, 70, 71], [72, 73, 74, 75, 76, 77, 78, 79, 80], [0, 1, 2, 9, 10, 11, 18, 19, 20], [3, 4, 5, 12, 13, 14, 21, 22, 23], [6, 7, 8, 15, 16, 17, 24, 25, 26], [27, 28, 29, 36, 37, 38, 45, 46, 47], [30, 31, 32, 39, 40, 41, 48, 49, 50], [33, 34, 35, 42, 43, 44, 51, 52, 53], [54, 55, 56, 63, 64, 65, 72, 73, 74], [57, 58, 59, 66, 67, 68, 75, 76, 77], [60, 61, 62, 69, 70, 71, 78, 79, 80], [0, 9, 18, 27, 36, 45, 54, 63, 72], [1, 10, 19, 28, 37, 46, 55, 64, 73], [2, 11, 20, 29, 38, 47, 56, 65, 74], [3, 12, 21, 30, 39, 48, 57, 66, 75], [4, 13, 22, 31, 40, 49, 58, 67, 76], [5, 14, 23, 32, 41, 50, 59, 68, 77], [6, 15, 24, 33, 42, 51, 60, 69, 78], [7, 16, 25, 34, 43, 52, 61, 70, 79], [8, 17, 26, 35, 44, 53, 62, 71, 80]]
   neighbors = sudoku_neighbors(csp_table, 81)   # each position p has its neighbors {p:[positions in same row/col/subblock], ...}
   start_time = time.time() 
   for line, puzzle in enumerate(puzzles):
      line, puzzle = line+1, puzzle.rstrip()
      print ("{}: {}".format(line, puzzle)) 
      if line==1:
        csp_table = sudoku_csp(int(len(puzzle)**0.5))
        neighbors = sudoku_neighbors(csp_table, len(puzzle))
      solution = solve(puzzle, neighbors)
      if solution == None: print ("No solution found.")
      else: 
         print ("{}{} {}".format(" "*(len(str(line))+2), solution, sum(ord(c) for c in solution) - (len(solution) * ord(min(solution)))))
if __name__ == '__main__': main()