
def first_fit(blocks, processes):
    memory = blocks.copy()
    allocation = [-1] * len(processes)

    for i in range(len(processes)):
        for j in range(len(memory)):
            if memory[j] >= processes[i]:
                allocation[i] = j
                memory[j] -= processes[i]
                break

    print("\nFirst Fit Memory Allocation")
    print("--------------------------------")

    for i in range(len(processes)):
        if allocation[i] != -1:
            print(
                f"Process {i + 1} ({processes[i]} KB) -> "
                f"Block {allocation[i] + 1}"
            )
        else:
            print(f"Process {i + 1} ({processes[i]} KB) -> Not Allocated")

    return allocation


def best_fit(blocks, processes):
    memory = blocks.copy()
    allocation = [-1] * len(processes)

    for i in range(len(processes)):
        best_index = -1

        for j in range(len(memory)):
            if memory[j] >= processes[i]:
                if best_index == -1 or memory[j] < memory[best_index]:
                    best_index = j

        if best_index != -1:
            allocation[i] = best_index
            memory[best_index] -= processes[i]

    print("\nBest Fit Memory Allocation")
    print("--------------------------------")

    for i in range(len(processes)):
        if allocation[i] != -1:
            print(
                f"Process {i + 1} ({processes[i]} KB) -> "
                f"Block {allocation[i] + 1}"
            )
        else:
            print(f"Process {i + 1} ({processes[i]} KB) -> Not Allocated")

    return allocation


def worst_fit(blocks, processes):
    memory = blocks.copy()
    allocation = [-1] * len(processes)

    for i in range(len(processes)):
        worst_index = -1

        for j in range(len(memory)):
            if memory[j] >= processes[i]:
                if worst_index == -1 or memory[j] > memory[worst_index]:
                    worst_index = j

        if worst_index != -1:
            allocation[i] = worst_index
            memory[worst_index] -= processes[i]

    print("\nWorst Fit Memory Allocation")
    print("--------------------------------")

    for i in range(len(processes)):
        if allocation[i] != -1:
            print(
                f"Process {i + 1} ({processes[i]} KB) -> "
                f"Block {allocation[i] + 1}"
            )
        else:
            print(f"Process {i + 1} ({processes[i]} KB) -> Not Allocated")

    return allocation
