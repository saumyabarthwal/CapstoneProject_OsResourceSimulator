
def fcfs_disk(requests, head):
    sequence = [head] + requests
    movement = 0

    for i in range(1, len(sequence)):
        movement += abs(sequence[i] - sequence[i - 1])

    print("\nFCFS Disk Scheduling")
    print("--------------------------------")
    print("Sequence:", sequence)
    print("Total Head Movement:", movement)

    return movement


def sstf(requests, head):
    pending = requests.copy()
    sequence = [head]
    movement = 0
    current = head

    while pending:
        closest = min(pending, key=lambda x: abs(x - current))

        movement += abs(closest - current)
        current = closest

        sequence.append(current)
        pending.remove(closest)

    print("\nSSTF Disk Scheduling")
    print("--------------------------------")
    print("Sequence:", sequence)
    print("Total Head Movement:", movement)

    return movement


def scan(requests, head, disk_size, direction="right"):
    left = sorted([r for r in requests if r < head])
    right = sorted([r for r in requests if r >= head])

    sequence = [head]

    if direction == "right":
        sequence += right
        if sequence[-1] != disk_size - 1:
            sequence.append(disk_size - 1)
        sequence += left[::-1]
    else:
        sequence += left[::-1]
        if sequence[-1] != 0:
            sequence.append(0)
        sequence += right

    movement = 0

    for i in range(1, len(sequence)):
        movement += abs(sequence[i] - sequence[i - 1])

    print("\nSCAN Disk Scheduling")
    print("--------------------------------")
    print("Sequence:", sequence)
    print("Total Head Movement:", movement)

    return movement


def c_scan(requests, head, disk_size):
    left = sorted([r for r in requests if r < head])
    right = sorted([r for r in requests if r >= head])

    sequence = [head] + right

    if left:
        sequence.append(disk_size - 1)
        sequence.append(0)
        sequence += left

    movement = 0

    for i in range(1, len(sequence)):
        movement += abs(sequence[i] - sequence[i - 1])

    print("\nC-SCAN Disk Scheduling")
    print("--------------------------------")
    print("Sequence:", sequence)
    print("Total Head Movement:", movement)

    return movement
