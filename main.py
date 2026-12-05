# Group: NJRT
# CPU Scheduling Simulator
# Algorithms: FCFS and Priority Scheduling

def read_processes(filename):
    processes = []

    with open(filename, "r") as file:
        for line in file:
            if line.startswith("#") or not line.strip():
                continue

            name, arrival, burst, priority = line.split()

            processes.append({
                "name": name,
                "arrival": int(arrival),
                "burst": int(burst),
                "priority": int(priority)
            })

    return processes

def fcfs(processes):
    processes = sorted(processes, key=lambda p: p["arrival"])

    current_time = 0
    results = []

    for p in processes:
        start_time = max(current_time, p["arrival"])
        finish_time = start_time + p["burst"]

        results.append({
            "name": p["name"],
            "start": start_time,
            "finish": finish_time
        })

        current_time = finish_time

    return results

def priority_scheduling(processes):
    processes = processes.copy()
    results = []
    current_time = 0

    while processes:
        available = [
            p for p in processes
            if p["arrival"] <= current_time
        ]

        if not available:
            current_time = min(p["arrival"] for p in processes)
            continue

        selected = min(
            available,
            key=lambda p: (p["priority"], p["arrival"], p["name"])
        )

        start_time = current_time
        finish_time = start_time + selected["burst"]

        results.append({
            "name": selected["name"],
            "start": start_time,
            "finish": finish_time
        })

        current_time = finish_time
        processes.remove(selected)

    return results

def calculate_metrics(processes, results):
    metrics = []

    for p in processes:
        for r in results:
            if p["name"] == r["name"]:
                turnaround = r["finish"] - p["arrival"]
                waiting = turnaround - p["burst"]
                response = r["start"] - p["arrival"]

                metrics.append({
                    "name": p["name"],
                    "finish": r["finish"],
                    "turnaround": turnaround,
                    "waiting": waiting,
                    "response": response
                })

    return metrics

def print_gantt_chart(results):
    print("\nGantt Chart:")

    if not results:
        return

    current_time = 0

    print("|", end="")
    print("0", end="")

    for item in results:
        if current_time < item["start"]:
            print(" | IDLE | {}".format(item["start"]), end="")

        print(" | {} | {}".format(
            item["name"], item["finish"]), end="")

        current_time = item["finish"]

def calculate_averages(metrics):
    count = len(metrics)

    if count == 0:
        return 0, 0, 0

    avg_waiting = sum(p["waiting"] for p in metrics) / count
    avg_turnaround = sum(p["turnaround"] for p in metrics) / count
    avg_response = sum(p["response"] for p in metrics) / count

    return avg_waiting, avg_turnaround, avg_response

    print()

def print_metrics_table(metrics):
    print("\nProcess | Finish | Turnaround | Waiting | Response")
    print("-" * 55)

    for p in metrics:
        print("{:<7} | {:<6} | {:<10} | {:<7} | {:<8}".format(
            p["name"],
            p["finish"],
            p["turnaround"],
            p["waiting"],
            p["response"]
        ))
   
def compare_algorithms(fcfs_avg, priority_avg):
    names = ["Waiting", "Turnaround", "Response"]

    for i in range(3):
        if fcfs_avg[i] < priority_avg[i]:
            print(names[i], ": FCFS is better")
        elif priority_avg[i] < fcfs_avg[i]:
            print(names[i], ": Priority is better")
        else:
            print(names[i], ": Both are equal")

if __name__ == "__main__":
    processes = read_processes("input.txt")

    for name, algorithm in [
        ("FCFS", fcfs),
        ("Priority", priority_scheduling)
    ]:
        results = algorithm(processes)
        metrics = calculate_metrics(processes, results)

        print("\n", name)
        print_gantt_chart(results)
        print_metrics_table(metrics)

        avg = calculate_averages(metrics)
        print("Average Waiting:", round(avg[0], 2))
        print("Average Turnaround:", round(avg[1], 2))
        print("Average Response:", round(avg[2], 2))
        print("\nAlgorithm Comparison:")
        fcfs_avg = calculate_averages(calculate_metrics(processes, fcfs(processes)))
        priority_avg = calculate_averages(calculate_metrics(processes, priority_scheduling(processes)))
        compare_algorithms(fcfs_avg, priority_avg)