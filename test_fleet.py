"""Unit tests for the LogiTrans fleet management prototype."""

import inspect
import io
import unittest
from contextlib import redirect_stdout

from fleet import Vehicle, PassengerCar, CargoTruck, generate_fleet_manifest


class FleetManagementTests(unittest.TestCase):

    def setUp(self):
        self.car = PassengerCar("PC-214", "Hyundai Tucson", 72.50, 5)
        self.truck = CargoTruck("CT-908", "Isuzu F-Series", 145.00, 8.5)

    def test_vehicle_is_abstract(self):
        with self.assertRaises(TypeError):
            Vehicle("V-001", "Generic Vehicle", 50.00)

    def test_daily_rate_getter_and_setter(self):
        self.assertEqual(self.car.get_daily_rate(), 72.50)
        self.car.set_daily_rate(79.00)
        self.assertEqual(self.car.get_daily_rate(), 79.00)

    def test_invalid_daily_rate_is_rejected(self):
        with self.assertRaises(ValueError):
            self.car.set_daily_rate(0)
        with self.assertRaises(ValueError):
            self.truck.set_daily_rate(-25)

    def test_passenger_car_formula(self):
        self.assertAlmostEqual(self.car.calculate_rental_cost(4), 365.00)

    def test_cargo_truck_formula(self):
        self.assertAlmostEqual(self.truck.calculate_rental_cost(4), 1005.00)

    def test_string_overloading(self):
        self.assertIn("Hyundai Tucson", str(self.car))
        self.assertIn("Isuzu F-Series", str(self.truck))

    def test_sorting_uses_daily_rate(self):
        car2 = PassengerCar("PC-305", "Kia Sportage", 68.00, 5)
        ordered = sorted([self.truck, self.car, car2])
        self.assertEqual([v.get_daily_rate() for v in ordered], [68.00, 72.50, 145.00])

    def test_polymorphic_manifest(self):
        stream = io.StringIO()
        with redirect_stdout(stream):
            total = generate_fleet_manifest([self.car, self.truck], 4)
        output = stream.getvalue()
        self.assertAlmostEqual(total, 1370.00)
        self.assertIn("PassengerCar", output)
        self.assertIn("CargoTruck", output)

    def test_manifest_has_no_type_based_billing_branch(self):
        source = inspect.getsource(generate_fleet_manifest)
        self.assertNotIn("isinstance(", source)
        self.assertNotIn("type(", source)


if __name__ == "__main__":
    unittest.main(verbosity=2)
