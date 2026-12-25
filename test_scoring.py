"""Unit tests for IQ scoring and grading logic in brainspark.py."""
import unittest
from unittest.mock import patch

# brainspark.py has top-level initialization only (no main() call on import),
# so importing determine_grade_and_label is safe.
from brainspark import determine_grade_and_label


class TestDetermineGradeAndLabel(unittest.TestCase):
    def test_perfect_score(self):
        self.assertEqual(determine_grade_and_label(10, 10), ("A+", "Genius", 145))

    def test_genius_boundary_90_percent(self):
        self.assertEqual(determine_grade_and_label(9, 10), ("A+", "Genius", 138))

    def test_very_intelligent_boundary_75_percent(self):
        self.assertEqual(determine_grade_and_label(3, 4), ("A", "Very Intelligent", 126))

    def test_above_average_boundary_60_percent(self):
        self.assertEqual(determine_grade_and_label(3, 5), ("B", "Above Average", 115))

    def test_average_boundary_40_percent(self):
        self.assertEqual(determine_grade_and_label(2, 5), ("C", "Average", 100))

    def test_needs_improvement(self):
        self.assertEqual(determine_grade_and_label(1, 5), ("D", "Needs Improvement", 85))

    def test_zero_score(self):
        self.assertEqual(determine_grade_and_label(0, 10), ("D", "Needs Improvement", 70))

    def test_zero_total_does_not_crash(self):
        self.assertEqual(determine_grade_and_label(0, 0), ("D", "Needs Improvement", 70))


if __name__ == "__main__":
    unittest.main()
