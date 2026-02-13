import time
import csv


def sumOfN2(n):
    start = time.time()
    theSum = 0

    for i in range(1, n + 1):
        theSum = theSum + i
    
    end = time.time()
    return theSum, end - start


def sumOfN3(n):
    start = time.time()
    theSum = (n * (n + 1)) / 2
    end = time.time()
    return theSum, end - start


if __name__ == "__main__":
    ns = [1, 100, 1_000, 10_000, 100_000, 1_000_000, 10_000_000, 100_000_000]
    print("Comparing iterative (sumOfN2) vs formula (sumOfN3)")
    results = [] #to store rows for CSV

    for n in ns:
        s2, t2 = sumOfN2(n)
        s3, t3 = sumOfN3(n)
        print(f"n={n}")
        print(f" sumOfN2 (loop): sum={int(s2)} time={t2:.7f} s")
        print(f" sumOfN3 (formula): sum={int(s3)} time={t3:.7f} s")
        print()
        results.append([n, t2, t3])
    #write results to CSV
    with open("task3.1_times.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["n", "time_sumOfN2_s", "time_sumOfN3_s"])
        writer.writerows(results)