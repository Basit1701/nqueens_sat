from pysat.solvers import Solver
from pysat.formula import CNF
from itertools import combinations
import sys

def queens(N):
    if N <= 3:
        return 0  # no solutions for N = 1, 2, 3

    def var(i, j):
        return i * N + j + 1

    cnf = CNF()

    # Row constraints: exactly one queen per row
    for i in range(N):
        row = [var(i, j) for j in range(N)]
        cnf.append(row)  # at least one
        for a, b in combinations(row, 2):
            cnf.append([-a, -b])  # at most one

    # Column constraints: exactly one queen per column
    for j in range(N):
        col = [var(i, j) for i in range(N)]
        cnf.append(col)
        for a, b in combinations(col, 2):
            cnf.append([-a, -b])

    # Diagonal constraints: at most one queen per diagonal
    for d in range(-N + 1, N):
        diag1 = [var(i, i - d) for i in range(N) if 0 <= i - d < N]
        diag2 = [var(i, N - 1 - i - d) for i in range(N) if 0 <= N - 1 - i - d < N]
        for a, b in combinations(diag1, 2):
            cnf.append([-a, -b])
        for a, b in combinations(diag2, 2):
            cnf.append([-a, -b])

    # Count all solutions using incremental SAT
    count = 0
    with Solver(name='g3', bootstrap_with=cnf.clauses) as solver:
        while solver.solve():
            model = solver.get_model()
            count += 1
            # block current solution
            solver.add_clause([-lit for lit in model if lit > 0 and abs(lit) <= N * N])

    return count

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python queens.py N")
        sys.exit(1)

    N = int(sys.argv[1])
    if N <= 3:
        print(f"There are no solutions for {N}-Queens.")
    else:
        print(f"Number of solutions for {N}-Queens: {queens(N)}")
