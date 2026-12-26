import unittest
from datetime import date

from diashabiles import add_business_days, business_days_between, holidays, is_business_day


class T(unittest.TestCase):
    def test_feriados_2026(self):
        h = holidays(2026)
        self.assertIn(date(2026, 2, 2), h)
        self.assertIn(date(2026, 3, 16), h)
        self.assertIn(date(2026, 11, 16), h)
        self.assertNotIn(date(2026, 10, 1), h)

    def test_transmision_poder(self):
        self.assertIn(date(2024, 10, 1), holidays(2024))
        self.assertIn(date(2030, 10, 1), holidays(2030))
        self.assertNotIn(date(2027, 10, 1), holidays(2027))

    def test_fin_de_semana(self):
        self.assertFalse(is_business_day(date(2026, 12, 26)))
        self.assertTrue(is_business_day(date(2026, 12, 28)))

    def test_sumar(self):
        # Fri 2026-12-18 + 5 business days skips the weekend and Dec 25
        self.assertEqual(add_business_days(date(2026, 12, 18), 5), date(2026, 12, 28))

    def test_restar(self):
        self.assertEqual(add_business_days(date(2026, 12, 28), -1), date(2026, 12, 24))

    def test_entre(self):
        self.assertEqual(business_days_between(date(2026, 12, 18), date(2026, 12, 28)), 5)
        self.assertEqual(business_days_between(date(2026, 12, 28), date(2026, 12, 18)), -5)


if __name__ == "__main__":
    unittest.main()