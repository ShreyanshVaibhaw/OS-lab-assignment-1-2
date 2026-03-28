class Proc:
    def __init__(self, pid, arr, burst, idx):
        self.pid = pid
        self.arr = arr
        self.burst = burst
        self.idx = idx
        self.comp = 0
        self.turn = 0
        self.wait = 0
        self.done = False


def copy_list(proc_list):
    return [Proc(x.pid, x.arr, x.burst, x.idx) for x in proc_list]


def show_input(proc_list):
    print("\nIN")
    print("PID AT BT")
    for proc in proc_list:
        print(proc.pid, proc.arr, proc.burst)


def show_result(proc_list, title):
    print(f"\n{title}")
    print("PID AT BT CT TAT WT")
    for proc in sorted(proc_list, key=lambda item: item.idx):
        print(proc.pid, proc.arr, proc.burst, proc.comp, proc.turn, proc.wait)


def show_gantt(chart, title):
    print(f"\n{title}")
    for name, _, _ in chart:
        print(f"| {name} ", end="")
    print("|")
    print(chart[0][1], end="")
    for _, _, end_time in chart:
        print("\t", end_time, sep="", end="")
    print()


def get_avg(proc_list):
    count = len(proc_list)
    avg_turn = sum(proc.turn for proc in proc_list) / count
    avg_wait = sum(proc.wait for proc in proc_list) / count
    return avg_turn, avg_wait


def run_fcfs(src_list):
    proc_list = copy_list(src_list)
    proc_list.sort(key=lambda proc: (proc.arr, proc.idx))
    now = 0
    chart = []
    for proc in proc_list:
        if now < proc.arr:
            chart.append(("I", now, proc.arr))
            now = proc.arr
        now += proc.burst
        proc.comp = now
        proc.turn = proc.comp - proc.arr
        proc.wait = proc.turn - proc.burst
        chart.append((proc.pid, now - proc.burst, now))
    return proc_list, chart


def run_sjf(src_list):
    proc_list = copy_list(src_list)
    total = len(proc_list)
    now = 0
    done_count = 0
    chart = []
    while done_count < total:
        ready = [proc for proc in proc_list if not proc.done and proc.arr <= now]
        if not ready:
            next_arr = min(proc.arr for proc in proc_list if not proc.done)
            chart.append(("I", now, next_arr))
            now = next_arr
            continue
        proc = min(ready, key=lambda item: (item.burst, item.arr, item.idx))
        now += proc.burst
        proc.comp = now
        proc.turn = proc.comp - proc.arr
        proc.wait = proc.turn - proc.burst
        proc.done = True
        done_count += 1
        chart.append((proc.pid, now - proc.burst, now))
    return proc_list, chart


proc_list = []
count = int(input("n: "))

for idx in range(count):
    print(f"\np{idx + 1}")
    pid = input("pid: ")
    arr = int(input("at: "))
    burst = int(input("bt: "))
    proc_list.append(Proc(pid, arr, burst, idx))

show_input(proc_list)

fcfs_list, fcfs_chart = run_fcfs(proc_list)
sjf_list, sjf_chart = run_sjf(proc_list)

fcfs_turn, fcfs_wait = get_avg(fcfs_list)
sjf_turn, sjf_wait = get_avg(sjf_list)

show_result(fcfs_list, "FCFS")
show_gantt(fcfs_chart, "GANTT FCFS")
print("avg tat:", round(fcfs_turn, 2))
print("avg wt :", round(fcfs_wait, 2))

show_result(sjf_list, "SJF")
show_gantt(sjf_chart, "GANTT SJF")
print("avg tat:", round(sjf_turn, 2))
print("avg wt :", round(sjf_wait, 2))

print("\nCMP")
if sjf_wait < fcfs_wait:
    print("SJF better")
elif fcfs_wait < sjf_wait:
    print("FCFS better")
else:
    print("Both same")
