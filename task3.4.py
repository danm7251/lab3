from timeit import Timer
import csv


def one_loop(n):
    total = 0
    for i in range(n):
        total += 1
    
    return total


def two_loops(n):
    total = 0
    for i in range(n):
        for j in range(n):
            total += 1
    
    return total

def three_loops(n):
    total = 0
    for i in range(n):
        for j in range(n):
            for k in range(n):
                total += 1
    
    return total

if __name__ == "__main__":
    ns = [1, 5, 10, 20, 30, 40, 50]
    print("Comparing 1, 2 and 3 loops.")
    results = [] #to store rows for CSV

    for n in ns:
        timer1 = Timer(f"one_loop({n})", "from __main__ import one_loop")
        timer2 = Timer(f"two_loops({n})", "from __main__ import two_loops")
        timer3 = Timer(f"three_loops({n})", "from __main__ import three_loops")

        time1 = timer1.timeit(number=1000)
        time2 = timer2.timeit(number=1000)
        time3 = timer3.timeit(number=1000)

        print(f"n={n}")
        print(f" 1 loop: time={time1:.7f} s")
        print(f" 2 loops: time={time2:.7f} s")
        print(f" 3 loops: time={time3:.7f} s")
        print()
        results.append([n, time1, time2, time3])
    #write results to CSV
    with open("task3.4_times.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["n", "time_1_loop_s", "time_2_loop_s", "time_3_loop_s"])
        writer.writerows(results)