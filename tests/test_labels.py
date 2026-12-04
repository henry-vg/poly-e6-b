import unittest

from inventory.labels import label


class LabelsTest(unittest.TestCase):
    def test_label(self):
        self.assertEqual(label("ab-1", 2), "AB-1 x2")
