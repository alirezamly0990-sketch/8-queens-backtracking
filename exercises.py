def exercise_1_safe_positions(n: int = 5, partial_q=None):
    """Page 24 - Safe positions: check row 3 for n=5, q=[2, 5]."""
    if partial_q is None:
        partial_q = [2, 5]

    r = len(partial_q) + 1
    safe_cols = []
    print(f"=== 1. Safe Positions (n={n}, q={partial_q}, checking row {r}) ===")

    for c in range(1, n + 1):
        threats = []
        for prev_r, prev_c in enumerate(partial_q, start=1):
            if c == prev_c:
                threats.append(f"Queen at ({prev_r}, {prev_c}) [same column]")
            elif abs(r - prev_r) == abs(c - prev_c):
                threats.append(f"Queen at ({prev_r}, {prev_c}) [same diagonal]")

        if not threats:
            safe_cols.append(c)
            print(f"  Column {c}: SAFE")
        else:
            print(f"  Column {c}: UNSAFE -> " + "; ".join(threats))

    print(f"  Valid columns for row {r}: {safe_cols}\n")


def exercise_2_undo(n: int = 5, partial_q=None):
    """Page 24 - Undo: show the three array entries cleared when removing the last queen."""
    if partial_q is None:
        partial_q = [2, 5, 3]

    r = len(partial_q)
    c = partial_q[-1]
    a = r - c + n
    b = r + c

    print(f"=== 2. Undo (n={n}, q={partial_q}) ===")
    print(f"  Removing queen at row r={r}, col c={c}:")
    print(f"  Set C[{c}] = False  (column)")
    print(f"  Set D[{a}] = False  (main diagonal: r - c + n = {r} - {c} + {n})")
    print(f"  Set S[{b}] = False  (anti-diagonal: r + c = {r} + {c})")
    print(f"  Set q[{r}] = 0\n")


def exercise_3_search_tree(n: int = 3):
    """Page 24 - Search tree: print complete valid-choice tree and counts for n=3."""
    q = [0] * (n + 1)
    C = [False] * (n + 1)
    D = [False] * (2 * n)
    S = [False] * (2 * n + 1)
    calls = 0
    column_checks = 0

    print(f"=== 3. Search Tree (n={n}) ===")

    def queens(r: int, depth: int):
        nonlocal calls, column_checks
        calls += 1
        indent = "  " * depth
        current_state = q[1:r]

        if r == n + 1:
            print(f"{indent}{current_state} -> SOLUTION")
            return

        has_child = False
        print(f"{indent}{current_state}")

        for c in range(1, n + 1):
            column_checks += 1
            a = r - c + n
            b = r + c
            if C[c] or D[a] or S[b]:
                continue

            has_child = True
            q[r] = c
            C[c] = D[a] = S[b] = True
            queens(r + 1, depth + 1)
            C[c] = D[a] = S[b] = False
            q[r] = 0

        if not has_child:
            print(f"{indent}  (dead end)")

    queens(1, 0)
    print(f"  Total calls: {calls}")
    print(f"  Total column checks: {column_checks}\n")


def exercise_4_trace(n: int = 5, start_col: int = 1):
    """Page 25 - Trace: trace from q=[1] to the first solution and list valid next columns."""
    q = [0] * (n + 1)
    C = [False] * (n + 1)
    D = [False] * (2 * n)
    S = [False] * (2 * n + 1)

    print(f"=== 4. Trace to First Solution (n={n}, q=[{start_col}]) ===")

    def valid_columns_for_row(r: int):
        return [
            c for c in range(1, n + 1)
            if not (C[c] or D[r - c + n] or S[r + c])
        ]

    def trace_queens(r: int) -> bool:
        if r == n + 1:
            print(f"  -> First solution reached: {q[1:]}\n")
            return True

        valid_cols = valid_columns_for_row(r)
        print(f"  Current q={q[1:r]} | Valid columns for row {r}: {valid_cols}")

        for c in valid_cols:
            a = r - c + n
            b = r + c
            q[r] = c
            C[c] = D[a] = S[b] = True

            if trace_queens(r + 1):
                return True

            C[c] = D[a] = S[b] = False
            q[r] = 0

        return False

    q[1] = start_col
    C[start_col] = D[1 - start_col + n] = S[1 + start_col] = True
    trace_queens(2)


def exercise_5_count(n: int = 5):
    """Page 25 - Count: count all solutions, recursive calls, and column checks."""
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
        if r == n + 1:
            solutions.append(q[1:].copy())
            return

        for c in range(1, n + 1):
            column_checks += 1
            a = r - c + n
            b = r + c
            if C[c] or D[a] or S[b]:
                continue

            q[r] = c
            C[c] = D[a] = S[b] = True
            queens(r + 1)
            C[c] = D[a] = S[b] = False
            q[r] = 0

    queens(1)
    print(f"=== 5. Count All Solutions (n={n}) ===")
    print(f"  Total solutions: {len(solutions)}")
    print(f"  Total recursive calls: {calls}")
    print(f"  Total column checks: {column_checks}\n")


def exercise_6_first_solution(n: int = 8):
    """Page 25 - First solution: QUEENS(r) -> bool, stops immediately after the first solution."""
    q = [0] * (n + 1)
    C = [False] * (n + 1)
    D = [False] * (2 * n)
    S = [False] * (2 * n + 1)

    def queens(r: int) -> bool:
        if r == n + 1:
            return True

        for c in range(1, n + 1):
            a = r - c + n
            b = r + c
            if C[c] or D[a] or S[b]:
                continue

            q[r] = c
            C[c] = D[a] = S[b] = True

            if queens(r + 1):
                return True

            C[c] = D[a] = S[b] = False
            q[r] = 0

        return False

    found = queens(1)
    print(f"=== 6. First Solution Only (n={n}) ===")
    print(f"  Found: {found}")
    if found:
        print(f"  First solution: {q[1:]}\n")


if __name__ == "__main__":
    exercise_1_safe_positions(n=5, partial_q=[2, 5])
    exercise_2_undo(n=5, partial_q=[2, 5, 3])
    exercise_3_search_tree(n=3)
    exercise_4_trace(n=5, start_col=1)
    exercise_5_count(n=5)
    exercise_6_first_solution(n=8)
