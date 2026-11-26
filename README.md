# OS Resource Simulator

## Project Overview

OS Resource Simulator is a Python-based application designed to demonstrate and simulate important operating system resource management techniques.

The project provides an integrated platform to understand process scheduling, memory allocation, deadlock management, and disk scheduling algorithms.

It also includes performance analysis to compare different algorithms using numerical results and graphical representations.

## Technologies Used

- Python
- Bash
- Matplotlib
- CSV
- Git and GitHub

## Project Modules

### 1. Process Scheduling

Implements the following algorithms:

- First Come First Serve (FCFS)
- Shortest Job First (SJF)
- Round Robin
- Priority Scheduling

### 2. Memory Management

Implements:

- First Fit
- Best Fit
- Worst Fit

### 3. Deadlock Management

Includes:

- Deadlock Detection
- Banker's Algorithm
- Safe Sequence Identification

### 4. Disk Scheduling

Implements:

- FCFS
- SSTF
- SCAN
- C-SCAN

### 5. Performance Analysis

- Compares algorithm performance.
- Displays numerical results.
- Generates bar charts using Matplotlib.
- Saves generated charts in the outputs folder.

## Project Structure

```text
OS_Resource_Simulator/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── modules/
│   ├── __init__.py
│   ├── process_scheduling.py
│   ├── memory_management.py
│   ├── deadlock.py
│   └── disk_scheduling.py
│
├── analysis/
│   ├── __init__.py
│   └── performance.py
│
├── scripts/
│   ├── run.sh
│   └── test.sh
│
├── tests/
│   ├── __init__.py
│   ├── test_process.py
│   ├── test_memory.py
│   ├── test_deadlock.py
│   └── test_disk.py
│
├── sample_inputs/
│   ├── processes.csv
│   ├── memory.csv
│   └── disk_requests.csv
│
├── outputs/
└── screenshots/
```

## Installation and Setup

### Step 1: Install Python

Install Python 3 or later.

### Step 2: Install Dependencies

Open the terminal in the project directory and execute:

```bash
pip install -r requirements.txt
```

### Step 3: Run the Application

Using Python:

```bash
python main.py
```

Using Bash:

```bash
bash scripts/run.sh
```

## Running Automated Tests

Execute:

```bash
python -m unittest discover -s tests -v
```

Or use the Bash script:

```bash
bash scripts/test.sh
```

## Sample Results

The project has been tested with sample datasets.

### Disk Scheduling Results

| Algorithm | Total Head Movement |
|---|---:|
| FCFS | 642 |
| SSTF | 208 |
| SCAN | 332 |
| C-SCAN | 391 |

SSTF achieved the lowest head movement for the sample dataset.

### Process Scheduling Results

| Algorithm | Average Waiting Time |
|---|---:|
| FCFS | 5.75 |
| SJF | 5.25 |
| Round Robin | 9.75 |
| Priority | 5.25 |

## Testing Results

The project includes automated unit tests for all four major resource management modules.

- Process Scheduling: 4 tests
- Memory Management: 3 tests
- Deadlock Management: 2 tests
- Disk Scheduling: 4 tests

Total: 13 tests passed successfully.

## Output Files

Generated performance charts are saved in the `outputs/` directory.

## Conclusion

The OS Resource Simulator demonstrates different operating system resource management algorithms through an integrated Python application. It helps compare algorithm performance, understand resource allocation, and observe deadlock handling using sample datasets.
