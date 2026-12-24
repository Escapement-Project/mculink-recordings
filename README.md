# MCU-Link recordings

Logic analyser recordings of MCU-Link probes driving a target's debug pins, in
[tickwave](https://github.com/Escapement-Project/tickwave)'s format. The
[measurements page](https://escapement-project.github.io/verge/measurements/) cites them: a figure
in its "On the wire" section opens the stretch of wire it comes from.

If you're after the firmware or its tool, start at [Verge](https://escapement-project.github.io/verge/).

Each set is a folder named by the date of its measurements. A recording, `NAME.tickwave`, carries
its sidecar, so it opens decoded and annotated on its own. The same sidecar sits beside it,
`NAME.annotations.toml`, written by hand. It says which of tickwave's decoders read the recording
and with what settings, and a reader decodes the recording from that. It names each SWD session by
the clock asked for, which the wire doesn't hold. It also says how a view of the recording starts:
the trace's colour, the key's words for who drives the line, and for cJTAG the channels, TCKC and
TMSC without SWO. Each recording holds a decode record too: what its decoders find over the whole
recording, so a view of any stretch decodes at once.

After a change to a sidecar, `tickwave bundle` puts it into the recording again, and `tickwave
decode NAME.tickwave --record` writes the record again. `uv run python -I check.py` checks with
tickwave that every recording carries its sidecar, that the sidecar holds, and that the record is
current; `--full` also decodes each recording whole and compares. tickwave's viewer opens a
recording from its URL or from disk, and its command line describes one with `tickwave info
NAME.tickwave`.

## 2026-11-04

The probe is an MCU-Link Pro running Verge, built with GCC at df11e14, or NXP's firmware V3.174.
SWD runs to an MSPM0L1306, JTAG and cJTAG to a CC1312R1. The analyser records each line every
1 ns. Its leads load the lines, so some reads take their data a cycle later than they do without
them, and the throughput behind these recordings is not the page's: those runs had nothing on the
lines.

| Recording | What it holds |
|---|---|
| `gcc-swd-reads` | Verge (GCC): 64 KiB flash reads at 50, 37.5, 30 and 10 MHz |
| `gcc-swd-reads-capture100000` | Verge (GCC): 64 KiB flash reads at 50, 37.5 and 30 MHz, capturing energy at 100,000 samples/s |
| `stock-swd-reads` | NXP's firmware: 64 KiB flash reads at 10, 20, 25 and 50 MHz |
| `gcc-jtag-probe-rs` | Verge (GCC): probe-rs JTAG throughput |
| `gcc-jtag-capture100000` | Verge (GCC): probe-rs JTAG throughput, capturing energy at 100,000 samples/s |
| `stock-jtag-probe-rs` | NXP's firmware: probe-rs JTAG throughput |
| `stock-reads` | NXP's firmware: 256 KiB JTAG reads at 1, 10, 20, 30 and 50 MHz |
| `gcc-oscan1-probe-rs` | Verge (GCC): probe-rs cJTAG OScan1 throughput |
| `gcc-oscan2-probe-rs` | Verge (GCC): probe-rs cJTAG OScan2 throughput |
| `gcc-oscan5-probe-rs` | Verge (GCC): probe-rs cJTAG OScan5 throughput |
| `gcc-oscan6-probe-rs` | Verge (GCC): probe-rs cJTAG OScan6 throughput |

The SWD recordings decode as SWD, then ADIv5 and MEM-AP. The SWD sessions are split at each pause
of 20 ms. Each session gives its clocks and the transfers whose acknowledge, parity or data periods
stand out, with how many there are. The cJTAG recordings decode as cJTAG's packets and frames, then
JTAG, JTAG-DP, ADIv5 and MEM-AP; the JTAG recordings as JTAG and the same three. Both also group
their clock's bursts by period, TCKC's or TCK's. In each SWD transfer and cJTAG packet the decoders
paint who drives the shared line, SWDIO or TMSC: the probe, the target, or in an SWD turnaround
neither.

In the SWD reads, each session states the request, read data and write data clocks it measured, in
MHz, and the sidecar adds the clock asked for. `wire-clock-request.chart.json`,
`wire-clock-read.chart.json` and `wire-clock-write.chart.json` chart them against the clock asked
for, in tickwave's chart format, and each point names the session it comes from. They name NXP's
firmware "Stock V3.174", as the measurements page's charts do. mculink-bench's
`tools/wire/wire_chart.py` writes them from the sessions.

## Licence

The recordings and their annotations are licensed under the Creative Commons Attribution 4.0
International licence (CC BY 4.0), in `LICENSE`. Credit the Escapement Project.
