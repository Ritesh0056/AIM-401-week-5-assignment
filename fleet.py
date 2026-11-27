"""LogiTrans Logistics - Object-Oriented Fleet Management Prototype."""

from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Abstract blueprint for all rental vehicles."""

    def __init__(self, vehicle_id, model, daily_rate):
        self.vehicle_id = vehicle_id
        self.model = model
        self.__daily_rate = None
        self.set_daily_rate(daily_rate)

    def get_daily_rate(self):
        return self.__daily_rate

    def set_daily_rate(self, daily_rate):
        if daily_rate <= 0.0:
            raise ValueError("Daily rental rate must be greater than 0.0.")
        self.__daily_rate = float(daily_rate)

    @abstractmethod
    def calculate_rental_cost(self, days):
        pass

    def __lt__(self, other):
        if not isinstance(other, Vehicle):
            return NotImplemented
        return self.get_daily_rate() < other.get_daily_rate()


class PassengerCar(Vehicle):
    def __init__(self, vehicle_id, model, daily_rate, num_seats):
        super().__init__(vehicle_id, model, daily_rate)
        if not isinstance(num_seats, int) or num_seats <= 0:
            raise ValueError("Number of seats must be a positive integer.")
        self.num_seats = num_seats

    def calculate_rental_cost(self, days):
        if days <= 0:
            raise ValueError("Rental days must be greater than 0.")
        return (self.get_daily_rate() * days) + (15.0 * self.num_seats)

    def __str__(self):
        return (
            f"PassengerCar | ID: {self.vehicle_id} | Model: {self.model} | "
            f"Seats: {self.num_seats} | Daily Rate: ${self.get_daily_rate():.2f}"
        )


class CargoTruck(Vehicle):
    def __init__(self, vehicle_id, model, daily_rate, cargo_capacity_tons):
        super().__init__(vehicle_id, model, daily_rate)
        if cargo_capacity_tons <= 0:
            raise ValueError("Cargo capacity must be greater than 0 tons.")
        self.cargo_capacity_tons = float(cargo_capacity_tons)

    def calculate_rental_cost(self, days):
        if days <= 0:
            raise ValueError("Rental days must be greater than 0.")
        return (self.get_daily_rate() * days) + (50.0 * self.cargo_capacity_tons)

    def __str__(self):
        return (
            f"CargoTruck | ID: {self.vehicle_id} | Model: {self.model} | "
            f"Capacity: {self.cargo_capacity_tons:.1f} tons | "
            f"Daily Rate: ${self.get_daily_rate():.2f}"
        )


def generate_fleet_manifest(fleet_list, days):
    """Process a mixed fleet polymorphically without type-based billing branches."""
    if days <= 0:
        raise ValueError("Rental days must be greater than 0.")

    print("=" * 78)
    print(f"LOGITRANS FLEET MANIFEST - {days} DAY RENTAL")
    print("=" * 78)

    grand_total = 0.0
    for vehicle in fleet_list:
        rental_cost = vehicle.calculate_rental_cost(days)
        grand_total += rental_cost
        print(vehicle)
        print(f"Rental Cost for {days} day(s): ${rental_cost:,.2f}")
        print("-" * 78)

    print(f"TOTAL FLEET RENTAL COST: ${grand_total:,.2f}")
    print("=" * 78)
    return grand_total
