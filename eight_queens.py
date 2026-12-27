def solve_n_queens(n: int = 8):
    q = [0] * (n + 1)         
    C = [False] * (n + 1)     
    D = [False] * (2 * n)      
    S = [False] * (2 * n + 1)  

    solutions = []
    calls = 0
    column_checks = 0

    def queens(r: int):
        nonlocal calls, column_checks
        calls += 1

        # Base case: all n queens are safely placed
        if r == n + 1:
            solutions.append(q[1:].copy())
            return

        for c in range(1, n + 1):
            column_checks += 1
            a = r - c + n
            b = r + c

            # Skip if column or either diagonal is already under attack
            if C[c] or D[a] or S[b]:
                continue

            # Place queen and mark column/diagonals as occupied (Apply)
            q[r] = c
            C[c] = D[a] = S[b] = True

            queens(r + 1)

            # Remove queen and restore state (Undo / Backtrack)
            C[c] = D[a] = S[b] = False
            q[r] = 0

    queens(1)
    return solutions, calls, column_checks


if __name__ == "__main__":
    n = 8
    solutions, calls, checks = solve_n_queens(n)

    print(f"Total solutions for {n}-Queens: {len(solutions)}")
    print(f"Total recursive calls: {calls:,}")
    print(f"Total column checks: {checks:,}")
    print(f"First solution: {solutions[0]}")
