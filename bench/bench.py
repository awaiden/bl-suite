#!/usr/bin/env python3
"""Compare rsdu and bldu: wall time (median), CPU time and peak RSS on a warm cache.

usage: bench.py RSDU BLDU TREE [TREE...]
"""
import os, statistics, subprocess, sys, time

RUNS = 10
CASES = [("total", ["-n", "-s"]), ("listing", ["-n"]), ("top 20 files", ["-n", "-t", "20"]),
         ("JSON export", ["-o", "-"]), ("total, 1 thread", ["-n", "-s", "--sequential"])]


def timed(cmd):
    start = time.perf_counter()
    p = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    _, status, usage = os.wait4(p.pid, 0)
    p.returncode = os.waitstatus_to_exitcode(status)
    if p.returncode:
        sys.exit(f"{cmd} failed with {p.returncode}")
    return time.perf_counter() - start, usage.ru_utime + usage.ru_stime


def peak_rss_mib(cmd):
    # GNU time forks from a tiny process, so the peak is not inherited from this interpreter.
    p = subprocess.run(["/usr/bin/time", "-f", "%M", *cmd], stdout=subprocess.DEVNULL,
                       stderr=subprocess.PIPE, text=True, check=True)
    return int(p.stderr.split()[-1]) / 1024


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    tools = sys.argv[1:3]
    for n, tree in enumerate(sys.argv[3:], 1):
        print(f"\ntree {n}\n\n| case | rsdu | bldu | bldu / rsdu | CPU rsdu / bldu | peak RSS rsdu / bldu |")
        print("|---|---|---|---|---|---|")
        for label, args in CASES:
            row = []
            for exe in tools:
                cmd = [exe, *args, tree]
                timed(cmd)  # warm the cache
                runs = [timed(cmd) for _ in range(RUNS)]
                row.append((statistics.median(r[0] for r in runs), statistics.median(r[1] for r in runs),
                            peak_rss_mib(cmd)))
            a, b = row
            print(f"| {label} | {a[0]*1000:.0f} ms | {b[0]*1000:.0f} ms | {b[0]/a[0]:.2f}x "
                  f"| {a[1]:.2f} s / {b[1]:.2f} s | {a[2]:.0f} / {b[2]:.0f} MiB |")


if __name__ == "__main__":
    main()
