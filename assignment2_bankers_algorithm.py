def read_mat(rows, cols, name):
    data = []
    print(f"\n{name}")
    for idx in range(rows):
        row = list(map(int, input(f"p{idx}: ").split()))
        if len(row) != cols:
            print("bad row")
            raise SystemExit
        data.append(row)
    return data


def show_mat(data, name):
    print(f"\n{name}")
    for idx, row in enumerate(data):
        print(f"P{idx}", *row)


def can_run(need_row, work):
    for need, cur in zip(need_row, work):
        if need > cur:
            return False
    return True


proc_count = int(input("p: "))
res_count = int(input("r: "))

alloc = read_mat(proc_count, res_count, "alloc")
max_need = read_mat(proc_count, res_count, "max")
avail = list(map(int, input("\nav: ").split()))

if len(avail) != res_count:
    print("bad av")
    raise SystemExit

for i in range(proc_count):
    for j in range(res_count):
        if alloc[i][j] > max_need[i][j]:
            print("bad input")
            raise SystemExit

need = []
for i in range(proc_count):
    row = []
    for j in range(res_count):
        row.append(max_need[i][j] - alloc[i][j])
    need.append(row)

show_mat(alloc, "ALLOC")
show_mat(max_need, "MAX")
show_mat(need, "NEED")
print("\nAV", *avail)

work = avail[:]
finish = [0] * proc_count
safe_seq = []

while len(safe_seq) < proc_count:
    found = 0
    for i in range(proc_count):
        if not finish[i] and can_run(need[i], work):
            safe_seq.append(i)
            finish[i] = 1
            for j in range(res_count):
                work[j] += alloc[i][j]
            found = 1
    if not found:
        break

print("\nANS")
if len(safe_seq) == proc_count:
    print("safe")
    print("seq:", " -> ".join(f"P{i}" for i in safe_seq))
else:
    print("unsafe")
    print("no seq")
