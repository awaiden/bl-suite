# rsdu vs bldu

Measured on 2026-12-30 with `bench.py`: Intel i5-11400H (12 threads), Linux 7.3, warm page
cache, median of 10 runs. `rsdu` 0.2.0 (release build), `bldu` built with Blood 0.0.26.

```sh
python3 -I bench/bench.py path/to/rsdu path/to/bldu SOME_DIR /usr
```

## Source trees with `node_modules` and `target` (about 700k entries, 30 GiB)

| case | rsdu | bldu | bldu / rsdu | CPU rsdu / bldu | peak RSS rsdu / bldu |
|---|---|---|---|---|---|
| total (`-n -s`) | 180 ms | 435 ms | 2.42x | 1.64 s / 2.36 s | 24 / 126 MiB |
| listing (`-n`) | 187 ms | 452 ms | 2.42x | 1.68 s / 2.37 s | 22 / 125 MiB |
| top 20 files (`-n -t 20`) | 185 ms | 407 ms | 2.20x | 1.72 s / 2.36 s | 96 / 127 MiB |
| JSON export (`-o -`) | 251 ms | 575 ms | 2.29x | 1.89 s / 2.53 s | 94 / 206 MiB |
| total, 1 thread | 963 ms | 1435 ms | 1.49x | 0.96 s / 1.42 s | 15 / 137 MiB |

## `/usr` (about 270k entries, 14 GiB)

| case | rsdu | bldu | bldu / rsdu | CPU rsdu / bldu | peak RSS rsdu / bldu |
|---|---|---|---|---|---|
| total (`-n -s`) | 64 ms | 135 ms | 2.12x | 0.52 s / 0.66 s | 7 / 43 MiB |
| listing (`-n`) | 61 ms | 138 ms | 2.27x | 0.51 s / 0.67 s | 7 / 50 MiB |
| top 20 files (`-n -t 20`) | 77 ms | 135 ms | 1.76x | 0.56 s / 0.67 s | 34 / 42 MiB |
| JSON export (`-o -`) | 88 ms | 186 ms | 2.11x | 0.58 s / 0.70 s | 34 / 74 MiB |
| total, 1 thread | 289 ms | 421 ms | 1.46x | 0.29 s / 0.42 s | 5 / 39 MiB |

## Reading the numbers

- `rsdu` is faster in every case. Earlier runs on the same machine gave ratios between 1.6x
  and 2.4x for the parallel cases, so treat the second digit as noise.
- **Same answers:** totals and the per-directory listing match `rsdu` on both trees' checked
  output (sizes and item counts, including hard-link accounting).
- **Memory:** `bldu` always keeps every entry in memory with full path strings queued per level;
  `rsdu` can drop most of that when it only needs a total.
- **Parallelism:** `bldu` scans one tree level at a time and waits for the level to finish;
  `rsdu` steals work across the whole tree.
- **Binary size:** `bldu` 1.7 MB, `rsdu` 3.0 MB.
- Cold-cache performance was not measured (needs root to drop caches).
