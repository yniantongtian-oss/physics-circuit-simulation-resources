import csv
import io
import math
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from rc_step import main, response


class StepTests(unittest.TestCase):
    def test_default_csv(self):
        stream = io.StringIO()
        with redirect_stdout(stream):
            main([])
        rows = csv.DictReader(io.StringIO(stream.getvalue()))
        self.assertEqual(rows.fieldnames, ["time_s", "voltage_V"])
        points = [(float(r["time_s"]), float(r["voltage_V"])) for r in rows]
        self.assertEqual(len(points), 101)
        self.assertEqual(points[0], (0, 0))
        self.assertEqual(points[20][0], 0.1)
        self.assertAlmostEqual(points[20][1], 5 * (1 - math.exp(-1)))
        self.assertEqual(points[-1][0], 0.5)
        self.assertTrue(
            all(a < c and b < d for (a, b), (c, d) in zip(points, points[1:]))
        )

    def test_units_and_step(self):
        time, voltage = list(response(1000, 1, 3.3, 5))[1]
        self.assertAlmostEqual(time, 0.001)
        self.assertAlmostEqual(voltage, 3.3 * (1 - math.exp(-1)))

    def test_bad_settings_and_existing_file(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stderr(io.StringIO()):
            path = Path(tmp) / "curve.csv"
            for flag, value in (
                ("--resistance-ohm", "0"),
                ("--capacitance-uf", "-1"),
                ("--step-v", "nan"),
                ("--intervals", "0"),
                ("--resistance-ohm", "inf"),
                ("--intervals", "1000001"),
            ):
                with (
                    self.subTest(flag=flag, value=value),
                    self.assertRaises(SystemExit),
                ):
                    main([flag, value, "--out", str(path)])
                self.assertFalse(path.exists())
            main(["--out", str(path)])
            before = path.read_bytes()
            with self.assertRaises(SystemExit):
                main(["--step-v", "3", "--out", str(path)])
            self.assertEqual(path.read_bytes(), before)
