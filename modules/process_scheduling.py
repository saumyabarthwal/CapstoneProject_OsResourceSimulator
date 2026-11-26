
def fcfs(processes):
    processes.sort(key=lambda p: p["arrival_time"])

    current_time = 0
    total_waiting_time = 0
    total_turnaround_time = 0

    print("\nFCFS Scheduling")
    print("--------------------------------")

    for process in processes:
        pid = process["pid"]
        arrival = process["arrival_time"]
        burst = process["burst_time"]

        if current_time < arrival:
            current_time = arrival

        waiting_time = current_time - arrival
        completion_time = current_time + burst
        turnaround_time = completion_time - arrival

        total_waiting_time += waiting_time
        total_turnaround_time += turnaround_time

        print(f"{pid}\t{arrival}\t{burst}\t{waiting_time}\t{turnaround_time}")

        current_time = completion_time

    count = len(processes)

    if count > 0:
        print("--------------------------------")
        print("Average Waiting Time:", total_waiting_time / count)
        print("Average Turnaround Time:", total_turnaround_time / count)


def sjf(processes):
    processes = processes.copy()
    current_time = 0
    completed = []
    total_waiting_time = 0
    total_turnaround_time = 0

    print("\nSJF Scheduling")
    print("--------------------------------")

    while len(completed) < len(processes):

        available = [
            p for p in processes
            if p not in completed and p["arrival_time"] <= current_time
        ]

        if not available:
            current_time += 1
            continue

        process = min(available, key=lambda p: p["burst_time"])

        arrival = process["arrival_time"]
        burst = process["burst_time"]

        waiting_time = current_time - arrival
        completion_time = current_time + burst
        turnaround_time = completion_time - arrival

        total_waiting_time += waiting_time
        total_turnaround_time += turnaround_time

        print(
            f'{process["pid"]}\t{arrival}\t{burst}\t'
            f'{waiting_time}\t{turnaround_time}'
        )

        current_time = completion_time
        completed.append(process)

    count = len(processes)

    if count > 0:
        print("--------------------------------")
        print("Average Waiting Time:", total_waiting_time / count)
        print("Average Turnaround Time:", total_turnaround_time / count)



from collections import deque


def round_robin(processes, quantum):
    if not processes:
        print("No processes available.")
        return

    if quantum <= 0:
        print("Time quantum must be greater than 0.")
        return

    processes = sorted(processes, key=lambda p: p["arrival_time"])

    remaining = {p["pid"]: p["burst_time"] for p in processes}
    completion = {}

    ready_queue = deque()
    current_time = 0
    index = 0

    while index < len(processes) or ready_queue:

        if not ready_queue and index < len(processes):
            current_time = max(
                current_time,
                processes[index]["arrival_time"]
            )

        while (index < len(processes) and
               processes[index]["arrival_time"] <= current_time):
            ready_queue.append(processes[index]["pid"])
            index += 1

        pid = ready_queue.popleft()

        execution_time = min(quantum, remaining[pid])

        current_time += execution_time
        remaining[pid] -= execution_time

        while (index < len(processes) and
               processes[index]["arrival_time"] <= current_time):
            ready_queue.append(processes[index]["pid"])
            index += 1

        if remaining[pid] > 0:
            ready_queue.append(pid)
        else:
            completion[pid] = current_time

    total_waiting_time = 0
    total_turnaround_time = 0

    print("\nRound Robin Scheduling")
    print("--------------------------------")

    for p in processes:
        pid = p["pid"]
        turnaround = completion[pid] - p["arrival_time"]
        waiting = turnaround - p["burst_time"]

        total_waiting_time += waiting
        total_turnaround_time += turnaround

        print(
            f'{pid}\t{p["arrival_time"]}\t{p["burst_time"]}\t'
            f'{waiting}\t{turnaround}'
        )

    count = len(processes)

    print("--------------------------------")
    print("Average Waiting Time:", total_waiting_time / count)
    print("Average Turnaround Time:", total_turnaround_time / count)


#Priority Scheduling

def priority_scheduling(processes):
    if not processes:
        print("No processes available.")
        return

    processes = processes.copy()

    current_time = 0
    completed = []
    total_waiting_time = 0
    total_turnaround_time = 0

    print("\nPriority Scheduling")
    print("--------------------------------")

    while len(completed) < len(processes):

        available = [
            p for p in processes
            if p not in completed
            and p["arrival_time"] <= current_time
        ]

        if not available:
            current_time = min(
                p["arrival_time"]
                for p in processes
                if p not in completed
            )
            continue

        process = min(
            available,
            key=lambda p: (p["priority"], p["arrival_time"])
        )

        arrival = process["arrival_time"]
        burst = process["burst_time"]

        waiting_time = current_time - arrival
        completion_time = current_time + burst
        turnaround_time = completion_time - arrival

        total_waiting_time += waiting_time
        total_turnaround_time += turnaround_time

        print(
            f'{process["pid"]}\t{arrival}\t{burst}\t'
            f'{process["priority"]}\t{waiting_time}\t'
            f'{turnaround_time}'
        )

        current_time = completion_time
        completed.append(process)

    count = len(processes)

    print("--------------------------------")
    print("Average Waiting Time:", total_waiting_time / count)
    print("Average Turnaround Time:", total_turnaround_time / count)
