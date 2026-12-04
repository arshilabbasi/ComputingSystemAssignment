import time

def run_experiment(workload):
    start_time = time.perf_counter()

    total = 0
    for number in range(workload):
        total += number

    end_time = time.perf_counter()

    execution_time = end_time - start_time
    return execution_time, total


workloads = [100000, 1000000, 5000000]

for workload in workloads:
    execution_time, result = run_experiment(workload)

    print("Workload:", workload)
    print("Result:", result)
    print("Execution time:", execution_time, "seconds")
    print("-" * 35)

