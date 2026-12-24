"""Export a synthetic RC charging curve, starting at zero volts, as SI-unit CSV."""

import argparse
import csv
import math
import sys
from pathlib import Path


def response(resistance_ohm, capacitance_uf, step_v, intervals):
    """Yield both endpoints and the interior samples over five time constants."""
    if not all(
        math.isfinite(v) and v > 0 for v in (resistance_ohm, capacitance_uf, step_v)
    ):
        raise ValueError(
            "resistance, capacitance and step voltage must be finite and positive"
        )
    if not 1 <= intervals <= 1_000_000:
        raise ValueError("intervals must be between 1 and 1000000")
    tau = resistance_ohm * (capacitance_uf * 1e-6)
    duration = 5 * tau
    if not math.isfinite(duration) or duration / intervals < sys.float_info.min:
        raise ValueError("time range cannot be represented at this resolution")
    for index in range(intervals + 1):
        scaled = 5 * index / intervals
        yield tau * scaled, -step_v * math.expm1(-scaled)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--resistance-ohm", type=float, default=10000)
    parser.add_argument("--capacitance-uf", type=float, default=10)
    parser.add_argument("--step-v", type=float, default=5)
    parser.add_argument(
        "--intervals", type=int, default=100, help="equal intervals over 5 RC"
    )
    parser.add_argument("--out", type=Path, help="new CSV file (default: stdout)")
    args = parser.parse_args(argv)
    try:
        rows = response(
            args.resistance_ohm, args.capacitance_uf, args.step_v, args.intervals
        )
        first = next(rows)  # Validate before creating a file.

        def write(stream):
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(("time_s", "voltage_V"))
            writer.writerow(first)
            for time, voltage in rows:
                writer.writerow((format(time, ".15g"), format(voltage, ".15g")))

        if args.out is None:
            write(sys.stdout)
        else:
            with args.out.open("x", encoding="utf-8", newline="") as stream:
                write(stream)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
