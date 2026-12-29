# rsdu vs bldu

Measured on 2026-12-30 with `bench.py`: Intel i5-11400H (12 threads), Linux 7.3, warm page
cache, median of 10 runs. `rsdu` 0.2.0 (release build), `bldu` built with Blood 0.0.26.

```sh
python3 -I bench/bench.py path/to/rsdu path/to/bldu SOME_DIR /usr
```

## Source trees with `node_modules` and `target` (about 700k entries, 30 GiB)

| case | rsdu | bldu | bldu / rsdu | CPU rsdu / bldu | peak RSS rsdu / bldu |
|---|---|---|---|---|---|
| total (`-n -s`) | 153 ms | 305 ms | 1.99x | 1.58 s / 2.08 s | 22 / 126 MiB |
| listing (`-n`) | 154 ms | 422 ms | 2.73x | 1.60 s / 2.34 s | 23 / 127 MiB |
| top 20 files (`-n -t 20`) | 327 ms | 457 ms | 1.40x | 1.93 s / 2.43 s | 96 / 127 MiB |
| JSON export (`-o -`) | 257 ms | 587 ms | 2.29x | 1.90 s / 2.52 s | 95 / 206 MiB |
| total, 1 thread | 827 ms | 1214 ms | 1.47x | 0.82 s / 1.21 s | 15 / 136 MiB |

## `/usr` (about 270k entries, 14 GiB)

| case | rsdu | bldu | bldu / rsdu | CPU rsdu / bldu | peak RSS rsdu / bldu |
|---|---|---|---|---|---|
| total (`-n -s`) | 61 ms | 126 ms | 2.08x | 0.50 s / 0.62 s | 7 / 42 MiB |
| listing (`-n`) | 63 ms | 112 ms | 1.79x | 0.50 s / 0.59 s | 7 / 50 MiB |
| top 20 files (`-n -t 20`) | 65 ms | 108 ms | 1.67x | 0.50 s / 0.59 s | 34 / 42 MiB |
| JSON export (`-o -`) | 69 ms | 158 ms | 2.30x | 0.51 s / 0.64 s | 34 / 75 MiB |
| total, 1 thread | 285 ms | 361 ms | 1.27x | 0.28 s / 0.36 s | 5 / 39 MiB |

## Reading the numbers

- `rsdu` is faster in every case. The machine was not idle and repeated runs moved parallel
  ratios between 1.4x and 2.7x (1.3x to 1.5x single-threaded), so read them as "about half the
  speed", not as exact figures.
- **Same answers:** 8289 output rows were identical on three trees across `-C`, `-a -C`, `-s`,
  `-s -a`, `-t 20` and `--depth 2` (sizes, item counts, markers, hard-link accounting).
- **Memory:** `bldu` always keeps every entry in memory with full path strings queued per level;
  `rsdu` can drop most of that when it only needs a total.
- **Parallelism:** `bldu` scans one tree level at a time and waits for the level to finish;
  `rsdu` steals work across the whole tree.
- **Binary size:** `bldu` 1.7 MB, `rsdu` 3.0 MB.
- Cold-cache performance was not measured (needs root to drop caches).
