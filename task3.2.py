import time
import csv


def one_loop(n):
    start = time.time()
    total = 0

    for i in range(n):
        total += 1
    
    end = time.time()
    return total, end - start


def two_loops(n):
    start = time.time()
    total = 0

    for i in range(n):
        for j in range(n):
            total += 1
    
    end = time.time()
    return total, end - start

def three_loops(n):
    start = time.time()
    total = 0

    for i in range(n):
        for j in range(n):
            for k in range(n):
                total += 1
    
    end = time.time()
    return total, end - start

if __name__ == "__main__":
    ns = [1, 5, 10, 20, 30, 40, 50]
    print("Comparing 1, 2 and 3 loops.")
    results = [] #to store rows for CSV

    for n in ns:
        l1, t1 = one_loop(n)
        l2, t2 = two_loops(n)
        l3, t3 = three_loops(n)
        print(f"n={n}")
        print(f" 1 loop: sum={int(l1)} time={t1:.7f} s")
        print(f" 1 loop: sum={int(l2)} time={t2:.7f} s")
        print(f" 1 loop: sum={int(l3)} time={t3:.7f} s")
        print()
        results.append([n, t1, t2, t3])
    #write results to CSV
    with open("task3.2_times.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["n", "time_1_loop_s", "time_2_loop_s", "time_3_loop_s"])
        writer.writerows(results)