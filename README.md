# Workload and Performance Experiment

## Overview

This project investigates how increasing the workload affects the execution time of a Python program. The experiment was conducted using two computing environments: a local Dell Latitude 3400 laptop and Google Colab.

The objective was to observe how processing time changes as the number of calculations increases and to compare the results across the two environments.

## Investigation Question

How does increasing the number of calculations affect the execution time of a Python program?

## Workload Sizes

Three workload sizes were tested:

- 100,000 calculations
- 1,000,000 calculations
- 5,000,000 calculations

Each workload was executed three times, and the average execution time was calculated.

## Computing Environments

### 1. Local Laptop

- Device: Dell Latitude 3400
- Processor: Intel Core i5-8365U
- RAM: 8 GB DDR4
- Operating System: Windows 11 Pro (64-bit)
- Python: 3.15.0
- Editor: Visual Studio Code

### 2. Google Colab

- Platform: Google Colab
- Operating System: Linux
- Python: 3.13.18
- Reported CPU cores: 1
- Reported logical CPUs: 2
- Reported RAM: 12.67 GB

Google Colab was used as a remote virtual computing environment for an additional comparison.

## Results

| Workload | Local Laptop Average (sec) | Google Colab Average (sec) |
|---:|---:|---:|
| 100,000 | 0.00387 | 0.00397 |
| 1,000,000 | 0.06267 | 0.04007 |
| 5,000,000 | 0.23249 | 0.19696 |

## Key Observations

- Execution time increased as workload size increased in both environments.
- Larger workloads required more processing time.
- The two environments produced different execution times.
- Repeated measurements helped make the comparison more reliable.

## Repository Contents

- `Local-Experiment/` — Python source code and local execution evidence.
- `Google-Colab/` — Colab notebook and remote execution evidence.

## How to Run

### Local Experiment

1. Install Python.
2. Download or clone this repository.
3. Open the `Local-Experiment` folder in a terminal.
4. Run:

```bash
py performance_test.py
```

### Google Colab

1. Open the notebook in the `Google-Colab` folder.
2. Upload it to Google Colab.
3. Run the code cells.

## Conclusion

The experiment demonstrated that increasing the number of calculations increases program execution time. It also showed that execution time can vary across different computing environments due to differences in their configurations and operating conditions.
