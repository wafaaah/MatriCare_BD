from datetime import date
from django.test import SimpleTestCase
from .utils import calculate_due_date, calculate_gestational_age

class PregnancyCalculationTests(SimpleTestCase):
    def test_edd_estimate(self):
        self.assertEqual(calculate_due_date(date(2026, 1, 1)), date(2026, 10, 8))

    def test_gestational_age(self):
        self.assertEqual(calculate_gestational_age(date(2026, 1, 1), date(2026, 3, 26)), (12, 0))
