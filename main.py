
import csv
import os

from modules.process_scheduling import (
    fcfs,
    sjf,
    round_robin,
    priority_scheduling
)

from modules.memory_management import (
    first_fit,
    best_fit,
    worst_fit
)

from modules.deadlock import (
    detect_deadlock,
    bankers_algorithm
)

from modules.disk_scheduling import (
    fcfs_disk,
    sstf,
    scan,
    c_scan
)

from analysis.performance import compare_performance


# LOAD PROCESS DATA FROM CSV
def load_processes():
    file_path = os.path.join("sample_inputs", "processes.csv")
    processes = []

    try:
        with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
            lines = (line for line in file if line.strip())
            reader = csv.DictReader(lines)

            if reader.fieldnames:
                reader.fieldnames = [
                    name.strip() for name in reader.fieldnames
                ]

            for row in reader:
                process = {
                    "pid": row["pid"].strip(),
                    "arrival_time": int(row["arrival"]),
                    "burst_time": int(row["burst"]),
                    "priority": int(row["priority"])
                }

                if process["arrival_time"] < 0 or process["burst_time"] <= 0:
                    raise ValueError("Invalid arrival or burst time.")

                processes.append(process)

        if not processes:
            raise ValueError("No process data found.")

        print("Process data loaded successfully!")
        return processes

    except FileNotFoundError:
        print("Error: processes.csv file not found.")
        return []

    except (ValueError, KeyError, AttributeError) as error:
        print("Invalid process CSV data:", error)
        return []


# LOAD MEMORY DATA FROM CSV
def load_memory_data():
    file_path = os.path.join("sample_inputs", "memory.csv")

    blocks = []
    processes = []

    try:
        with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
            lines = (line for line in file if line.strip())
            reader = csv.DictReader(lines)

            if reader.fieldnames:
                reader.fieldnames = [
                    name.strip() for name in reader.fieldnames
                ]

            for row in reader:
                item_type = row["type"].strip().lower()
                size = int(row["size"])

                if size <= 0:
                    raise ValueError("Memory sizes must be positive.")

                if item_type == "block":
                    blocks.append(size)

                elif item_type == "process":
                    processes.append(size)

                else:
                    raise ValueError("Invalid memory type: " + item_type)

        if not blocks or not processes:
            raise ValueError("Memory blocks or processes are missing.")

        print("Memory data loaded successfully!")
        return blocks, processes

    except FileNotFoundError:
        print("Error: memory.csv file not found.")
        return [], []

    except (ValueError, KeyError, AttributeError) as error:
        print("Invalid memory CSV data:", error)
        return [], []


# LOAD DISK DATA FROM CSV
def load_disk_data():
    file_path = os.path.join("sample_inputs", "disk_requests.csv")

    requests = []
    head = None
    disk_size = None

    try:
        with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
            lines = (line for line in file if line.strip())
            reader = csv.DictReader(lines)

            if reader.fieldnames:
                reader.fieldnames = [
                    name.strip() for name in reader.fieldnames
                ]

            for row in reader:
                if row["head"].strip():
                    head = int(row["head"])

                if row["disk_size"].strip():
                    disk_size = int(row["disk_size"])

                if row["request"].strip():
                    requests.append(int(row["request"]))

        if head is None or disk_size is None or not requests:
            raise ValueError("Disk head, size or requests are missing.")

        if disk_size <= 0 or head < 0 or head >= disk_size:
            raise ValueError("Invalid head position or disk size.")

        if any(r < 0 or r >= disk_size for r in requests):
            raise ValueError("A disk request is outside the disk range.")

        print("Disk data loaded successfully!")
        return requests, head, disk_size

    except FileNotFoundError:
        print("Error: disk_requests.csv file not found.")
        return [], 0, 0

    except (ValueError, KeyError, AttributeError) as error:
        print("Invalid disk CSV data:", error)
        return [], 0, 0


# PROCESS SCHEDULING
def process_menu():
    print("\n--- PROCESS SCHEDULING ---")

    processes = load_processes()

    if not processes:
        return

    print("\n1. FCFS")
    print("2. SJF")
    print("3. Round Robin")
    print("4. Priority Scheduling")
    print("5. Run All Algorithms")

    choice = input("Enter your choice: ")

    if choice == "1":
        fcfs(processes.copy())

    elif choice == "2":
        sjf(processes.copy())

    elif choice == "3":
        round_robin(processes.copy(), 2)

    elif choice == "4":
        priority_scheduling(processes.copy())

    elif choice == "5":
        fcfs(processes.copy())
        sjf(processes.copy())
        round_robin(processes.copy(), 2)
        priority_scheduling(processes.copy())

    else:
        print("Invalid choice!")


# MEMORY MANAGEMENT
def memory_menu():
    print("\n--- MEMORY MANAGEMENT ---")

    blocks, processes = load_memory_data()

    if not blocks or not processes:
        return

    print("\nMemory Blocks:", blocks)
    print("Processes:", processes)

    first_fit(blocks.copy(), processes.copy())
    best_fit(blocks.copy(), processes.copy())
    worst_fit(blocks.copy(), processes.copy())


# DEADLOCK MANAGEMENT
def deadlock_menu():
    available = [3, 3, 2]

    allocation = [
        [0, 1, 0],
        [2, 0, 0],
        [3, 0, 2],
        [2, 1, 1],
        [0, 0, 2]
    ]

    maximum = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2],
        [2, 2, 2],
        [4, 3, 3]
    ]

    request = [
        [7, 4, 3],
        [1, 2, 2],
        [6, 0, 0],
        [0, 1, 1],
        [4, 3, 1]
    ]

    print("\n--- DEADLOCK MANAGEMENT ---")

    detect_deadlock(available, allocation, request)
    bankers_algorithm(available, allocation, maximum)


# DISK SCHEDULING
def disk_menu():
    print("\n--- DISK SCHEDULING ---")

    requests, head, disk_size = load_disk_data()

    if not requests:
        return

    print("Requests:", requests)
    print("Initial Head Position:", head)
    print("Disk Size:", disk_size)

    fcfs_disk(requests.copy(), head)
    sstf(requests.copy(), head)
    scan(requests.copy(), head, disk_size)
    c_scan(requests.copy(), head, disk_size)


# PERFORMANCE ANALYSIS
def performance_menu():
    print("\n--- PERFORMANCE ANALYSIS ---")

    requests, head, disk_size = load_disk_data()

    if not requests:
        return

    results = {
        "FCFS": fcfs_disk(requests.copy(), head),
        "SSTF": sstf(requests.copy(), head),
        "SCAN": scan(requests.copy(), head, disk_size),
        "C-SCAN": c_scan(requests.copy(), head, disk_size)
    }

    compare_performance(
        results,
        "Head Movement",
        "Disk Scheduling Algorithm Comparison",
        "disk_comparison.png"
    )


# MAIN MENU
def main():
    while True:
        print("\n================================")
        print("       OS RESOURCE SIMULATOR")
        print("================================")

        print("1. Process Scheduling")
        print("2. Memory Management")
        print("3. Deadlock Management")
        print("4. Disk Scheduling")
        print("5. Performance Analysis")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            process_menu()

        elif choice == "2":
            memory_menu()

        elif choice == "3":
            deadlock_menu()

        elif choice == "4":
            disk_menu()

        elif choice == "5":
            performance_menu()

        elif choice == "6":
            print("\nThank you for using OS Resource Simulator!")
            break

        else:
            print("\nInvalid choice! Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
