
import time

def run_experiment(workload):
    start_time = time.perf_counter()

    total = 0

    for number in range(workload):
        total += number

    end_time = time.perf_counter()

    return end_time - start_time


workloads = [100000, 1000000, 5000000]

for workload in workloads:
    times = []

    print("Workload:", workload)

    for run in range(1, 4):
        execution_time = run_experiment(workload)
        times.append(execution_time)

        print("Run", run, ":", execution_time, "seconds")

    average = sum(times) / len(times)

    print("Average:", average, "seconds")
    print("-" * 40)
