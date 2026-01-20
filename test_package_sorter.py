"""
Test suite for package sorting functionality.
"""

import unittest
from package_sorter import sort


class TestPackageSorter(unittest.TestCase):
    """Test cases for the package sorting function."""

    def test_standard_small_package(self):
        """Test a small, light package returns STANDARD."""
        result = sort(10, 10, 10, 5)
        self.assertEqual(result, "STANDARD")

    def test_standard_large_but_not_bulky(self):
        """Test a package that's large but below bulky thresholds."""
        result = sort(100, 100, 99, 10)
        self.assertEqual(result, "STANDARD")

    def test_bulky_by_volume(self):
        """Test package is SPECIAL when bulky by volume (>= 1,000,000 cm³)."""
        result = sort(100, 100, 100, 10)
        self.assertEqual(result, "SPECIAL")

    def test_bulky_by_volume_exceeds_threshold(self):
        """Test package is SPECIAL when volume exceeds threshold."""
        result = sort(150, 100, 100, 10)
        self.assertEqual(result, "SPECIAL")

    def test_bulky_by_width(self):
        """Test package is SPECIAL when width >= 150 cm."""
        result = sort(150, 10, 10, 5)
        self.assertEqual(result, "SPECIAL")

    def test_bulky_by_height(self):
        """Test package is SPECIAL when height >= 150 cm."""
        result = sort(10, 150, 10, 5)
        self.assertEqual(result, "SPECIAL")

    def test_bulky_by_length(self):
        """Test package is SPECIAL when length >= 150 cm."""
        result = sort(10, 10, 150, 5)
        self.assertEqual(result, "SPECIAL")

    def test_heavy_exactly_20kg(self):
        """Test package is SPECIAL when mass is exactly 20 kg."""
        result = sort(10, 10, 10, 20)
        self.assertEqual(result, "SPECIAL")

    def test_heavy_exceeds_threshold(self):
        """Test package is SPECIAL when mass exceeds 20 kg."""
        result = sort(10, 10, 10, 25)
        self.assertEqual(result, "SPECIAL")

    def test_heavy_just_below_threshold(self):
        """Test package is STANDARD when mass is just below 20 kg."""
        result = sort(10, 10, 10, 19.99)
        self.assertEqual(result, "STANDARD")

    def test_rejected_bulky_by_volume_and_heavy(self):
        """Test package is REJECTED when both bulky (volume) and heavy."""
        result = sort(100, 100, 100, 20)
        self.assertEqual(result, "REJECTED")

    def test_rejected_bulky_by_dimension_and_heavy(self):
        """Test package is REJECTED when both bulky (dimension) and heavy."""
        result = sort(150, 10, 10, 25)
        self.assertEqual(result, "REJECTED")

    def test_rejected_all_thresholds_exceeded(self):
        """Test package is REJECTED when all thresholds are exceeded."""
        result = sort(200, 200, 200, 50)
        self.assertEqual(result, "REJECTED")

    def test_edge_case_volume_just_below_threshold(self):
        """Test package is STANDARD when volume is just below 1,000,000 cm³."""
        result = sort(99, 99, 99, 10)
        self.assertEqual(result, "STANDARD")

    def test_edge_case_dimension_just_below_threshold(self):
        """Test package is STANDARD when dimension is just below 150 cm."""
        result = sort(149, 10, 10, 10)
        self.assertEqual(result, "STANDARD")

    def test_zero_dimensions(self):
        """Test handling of zero dimensions."""
        result = sort(0, 0, 0, 0)
        self.assertEqual(result, "STANDARD")

    def test_small_box_standard_shipping(self):
        """Test typical small package for standard shipping."""
        result = sort(30, 20, 15, 2)
        self.assertEqual(result, "STANDARD")

    def test_large_tv_box(self):
        """Test large TV box (bulky by dimension)."""
        result = sort(160, 90, 10, 15)
        self.assertEqual(result, "SPECIAL")

    def test_furniture_package(self):
        """Test large furniture package (bulky and heavy)."""
        result = sort(200, 100, 50, 35)
        self.assertEqual(result, "REJECTED")

    def test_dense_small_package(self):
        """Test small but heavy package."""
        result = sort(20, 20, 20, 25)
        self.assertEqual(result, "SPECIAL")


if __name__ == "__main__":
    unittest.main()
