import sys; args = sys.argv[1:]
puzzles = open("puzzles.txt").read().splitlines()
#puzzles = open(args[0]).read().splitlines()
import time

# mrv: choose variable w fewest legal values 
def select_unassigned_var(assignment, variables, neighbors):
   l = [(len(variables[i]), i) for i in range(81) if assignment[i]=='.']
   m = min(l)
   return m[1]

def ordered_domain(var_index, variables, q_table):
   #chose numbers w lowest count in q table 
   return sorted(variables[var_index], key=q_table.get)

def update_variables(value, var_index, assignment, variables, neighbors):
   for n in neighbors[var_index]: 
      if value in variables[n]: 
         variables[n].remove(value)

def un_update_vars(value, var_index, assignment, variables, neighbors):
   for n in neighbors[var_index]: 
      l = [assignment[i] for i in neighbors[n] if assignment[i]!='.']
      if value not in l and value not in variables[n]: 
        variables[n].append(value)
      
def solve(puzzle, neighbors):
   variables, assignment, q_table = initialize_ds(puzzle, neighbors)  # q_table is quantity table {'1': number of value '1' occurred, ...}
   result = recursive_backtracking(assignment, variables, neighbors, q_table)
   if result != None: return "".join(result)
   return None 

def recursive_backtracking(assignment, variables, neighbors, q_table):
   if complete(q_table): 
      return assignment
   i = select_unassigned_var(assignment, variables, neighbors)
   for v in ordered_domain(i, variables, q_table):
      assignment[i] = v
      q_table[v] += 1
      update_variables(v, i, assignment, variables, neighbors)
      result = recursive_backtracking(assignment, variables, neighbors, q_table)
      if result!= None: return result
      assignment[i] = '.'
      q_table[v] -= 1
      un_update_vars(v, i, assignment, variables, neighbors)
   return None

def sudoku_csp(n=9):
   csp = []
   for i in range(9): 
      csp.append([x+9*i for x in range(9)])
   for x in range(0,9,3): 
    for y in range(0,9,3): 
        csp.append([csp[x+i][n] for i in range(3) for n in range(y,y+3)])
   for i in range(9):
    csp.append([i+9*x for x in range(9)])
   return csp

def sudoku_neighbors(csp_table): # {0:[0, 1, 2, 3, 4, ...., 8, 9, 18, 27, 10, 11, 19, 20], 1:
   n = {i: set() for i in range(81)}
   for l in csp_table: 
      for i in l: 
         n[i].update(v for v in l if v!=i)
   return n

def initialize_ds(puzzle, neighbors):
   assignment = list(puzzle) #list of strings
   vars = {i:[] for i in range(81)}
   for i,v in enumerate(assignment): 
      if v == '.': 
         vals = [assignment[n] for n in neighbors[i] if assignment[n] != '.']
         vars[i] = [str(x) for x in range(1, 10) if str(x) not in vals]
         if len(vars[i]) == 1:
            v = vars[i][0] 
            assignment[i] = v
            for n in neighbors[i]: 
               if v in vars[n]: 
                  vars[n].remove(v)
   q_table = {str(i): assignment.count(str(i)) for i in range(1, 10)}
   return vars, assignment, q_table

# sum of all ascii code of each char - (length of the solution * ascii code of min char)
def checksum(solution):
   s = sum(ord(c) for c in solution) - (len(solution) * ord(min(solution)))
   return s

def complete(q_table):
   return all(n == 9 for n in q_table.values())

def main():
   csp_table = sudoku_csp()   # rows, cols, and sub_blocks
   neighbors = sudoku_neighbors(csp_table)   # each position p has its neighbors {p:[positions in same row/col/subblock], ...}
   start_time = time.time()
   for line, puzzle in enumerate(puzzles):
      line, puzzle = line+1, puzzle.rstrip()
      print ("{}: {}".format(line, puzzle)) 
      solution = solve(puzzle, neighbors)
      if solution == None:print ("No solution found."); break
      print ("{}{} {}".format(" "*(len(str(line))+2), solution, checksum(solution)))
      if line==70: break
   print ("Duration:", (time.time() - start_time))
if __name__ == '__main__': main()
