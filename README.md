# bloodtools

[`rs-suite`](https://github.com/awaiden/rs-suite) rewritten in [Blood](https://github.com/anomalyco/blood):
nine Linux system utilities in one workspace.

> Blood is pre-alpha and changes without backward compatibility. The toolchain is pinned to
> `0.0.26` in `workspace.blood`.

| Tool | rs-suite | What it does |
|---|---|---|
| `bldu` | `rsdu` | Parallel disk usage analyzer: TUI, listing, ncdu JSON export |
| `blfetch` | `rsfetch` | System information |
| `blfind` | `rsfind` | File finder with `.gitignore` support and a fuzzy picker |
| `blgrep` | `rsgrep` | Parallel content search |
| `bllog` | `rslog` | Log file and journald viewer |
| `blnet` | `rsnet` | Bandwidth per interface, process and connection |
| `blsock` | `rssock` | TCP, UDP and UNIX socket explorer |
| `blsvc` | `rssvc` | systemd unit manager |
| `bltop` | `rstop` | System and process monitor |

## Install

Needs Linux, Clang 16+ and [Blood](https://github.com/anomalyco/blood#get-started).

```sh
git clone https://github.com/awaiden/bloodtools
cd bloodtools
./install.sh            # all tools into ~/.local/bin
./install.sh bldu bltop # or only some
```

Every tool has `--help`. Some call system programs: `bllog` and `blsvc` use `journalctl` and
`systemctl`, `blnet` uses `ss`, `bldu -d` and `blfetch` use `df`, `blfetch` uses `lspci`.

## Layout

```text
crates/bl-common   formatting, /proc and socket readers, file walking, terminal layer
crates/<tool>      one package per tool
bench              rsdu vs bldu comparison
```

```sh
blood check && blood test
blood build bldu.main -o bin/bldu
```

## Differences from rs-suite

This is a port of the core of each tool, not a flag-for-flag copy (about 3.6k lines of Blood
against 31k lines of Rust).

| Tool | Not ported |
|---|---|
| `bldu` | JSON import, `--ignore-from`, `--output-attrs`, `--max-cores`, `--si`, `-k`, `--no-prefix`, `--reverse-sort`, mtime column, item info panel |
| `blfetch` | module selection, logo selection (only five logos), local IP and battery |
| `blfind` | preview pane, multi-select, reading candidates from stdin, `--print0`, `--full-path`, `--absolute-path`, `--follow`, `--min-depth`, `--max-results`, `--list-details`, `--color` |
| `blgrep` | split-pane preview (the picker only lists matches) |
| `bllog` | split detail view |
| `blnet` | packet capture, so per-process rates cover **TCP only** (from `ss` counters); DNS resolution, unit families, sorting and filtering |
| `blsock` | service names (addresses are always numeric) |
| `blsvc` | split pane (details open as a separate view) |
| `bltop` | sparklines, network meters, tree collapsing, signals other than TERM and KILL |

macOS is not supported. Non-UTF-8 file names are skipped by `bldu`.

## License

MIT, see [LICENSE](LICENSE).
