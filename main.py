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

if __name__ == "__main__":
    processes = read_processes("input.txt")

    fcfs_results = fcfs(processes)

    metrics = calculate_metrics(processes, fcfs_results)

    print("FCFS TEST")
    for item in metrics:
        print(item)

    print("Number of processes:", len(processes))