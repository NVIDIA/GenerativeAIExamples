# SPDX-FileCopyrightText: Copyright (c) 2026 Joshua Raja
# SPDX-License-Identifier: Apache-2.0

import sys
import unittest
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from violin_plots import plot_violin


class ViolinPlotTests(unittest.TestCase):
    def test_grouped_plot_drops_missing_rows_and_returns_figure(self):
        df = pd.DataFrame({
            "team": ["A", "A", "B", "B", "B", None],
            "score": [1.0, 2.0, 3.0, 4.0, None, 9.0],
        })
        fig = plot_violin(df, "score", "team")
        try:
            self.assertIsInstance(fig, plt.Figure)
            self.assertEqual(fig.axes[0].get_xlabel(), "team")
            self.assertEqual(fig.axes[0].get_ylabel(), "score")
            self.assertEqual(len(fig.axes[0].collections), 2)
        finally:
            plt.close(fig)

    def test_ungrouped_distribution(self):
        fig = plot_violin(pd.DataFrame({"score": [1, 2, 3]}), "score")
        try:
            self.assertIsInstance(fig, plt.Figure)
            self.assertEqual(fig.axes[0].get_ylabel(), "score")
        finally:
            plt.close(fig)

    def test_invalid_columns_and_empty_data(self):
        df = pd.DataFrame({"category": ["A", None], "score": [None, 2]})
        for value, category, error in (
            ("missing", None, "Unknown value column"),
            ("category", None, "must be numeric"),
            ("score", "missing", "Unknown category column"),
            ("score", "category", "No non-missing values"),
        ):
            with self.subTest(value=value, category=category):
                with self.assertRaisesRegex(ValueError, error):
                    plot_violin(df, value, category)


if __name__ == "__main__":
    unittest.main()
