
def detect_deadlock(available, allocation, request):
    n = len(allocation)

    work = available.copy()
    finish = [False] * n

    for i in range(n):
        if sum(allocation[i]) == 0:
            finish[i] = True

    while True:
        found = False

        for i in range(n):
            if not finish[i]:
                can_finish = True

                for j in range(len(available)):
                    if request[i][j] > work[j]:
                        can_finish = False
                        break

                if can_finish:
                    for j in range(len(available)):
                        work[j] += allocation[i][j]

                    finish[i] = True
                    found = True

        if not found:
            break

    deadlocked = [
        f"P{i + 1}" for i in range(n) if not finish[i]
    ]

    print("\nDeadlock Detection")
    print("--------------------------------")

    if deadlocked:
        print("Deadlock detected!")
        print("Processes involved:", deadlocked)
    else:
        print("No deadlock detected.")

    return deadlocked


def bankers_algorithm(available, allocation, maximum):
    n = len(allocation)
    m = len(available)

    need = []

    for i in range(n):
        row = []
        for j in range(m):
            row.append(maximum[i][j] - allocation[i][j])
        need.append(row)

    work = available.copy()
    finish = [False] * n
    safe_sequence = []

    while len(safe_sequence) < n:
        found = False

        for i in range(n):
            if not finish[i]:
                can_allocate = True

                for j in range(m):
                    if need[i][j] > work[j]:
                        can_allocate = False
                        break

                if can_allocate:
                    for j in range(m):
                        work[j] += allocation[i][j]

                    safe_sequence.append(f"P{i + 1}")
                    finish[i] = True
                    found = True

        if not found:
            break

    print("\nBanker's Algorithm")
    print("--------------------------------")

    if len(safe_sequence) == n:
        print("System is in a SAFE state.")
        print("Safe Sequence:", " -> ".join(safe_sequence))
        return True
    else:
        print("System is in an UNSAFE state.")
        print("No safe sequence exists.")
        return False
