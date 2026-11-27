# LogiTrans Logistics - Object-Oriented Fleet Management Prototype

**Course:** AIM 401 - Python Programming for Data Science  
**Student:** Ritesh Shrestha  
**Project:** Lesson 5 Individual Assignment

## Project Overview

This project is an object-oriented fleet management prototype for **LogiTrans Logistics**. It models passenger cars and cargo trucks while demonstrating **abstraction, encapsulation, inheritance, and polymorphism**.

It also demonstrates operator overloading with `__str__()` and `__lt__()`, validation with exceptions, and mixed-fleet processing without hardcoded type-based billing logic.

## OOP Requirements

### 1. Abstraction
`Vehicle` inherits from `ABC` and declares `calculate_rental_cost(days)` as an abstract method. `Vehicle` cannot be instantiated directly.

### 2. Encapsulation
The daily rental rate is stored as `__daily_rate`. Public methods `get_daily_rate()` and `set_daily_rate()` control access. The setter rejects values less than or equal to `0.0` by raising `ValueError`.

### 3. Inheritance
`PassengerCar` and `CargoTruck` inherit from `Vehicle` and both use `super().__init__(...)`.

### 4. Polymorphism
Both subclasses override `calculate_rental_cost(days)`.

Passenger car formula:

```text
Cost = (daily_rate x days) + (15.0 x num_seats)
```

Cargo truck formula:

```text
Cost = (daily_rate x days) + (50.0 x cargo_capacity_tons)
```

`generate_fleet_manifest()` processes a mixed list with the same method call and does not use `isinstance()` or `type()` to choose billing logic.

## Operator Overloading

- `__str__()` returns readable vehicle descriptions.
- `__lt__()` lets `sorted()` order vehicles by daily rental rate.

## Files

- `fleet.py` - implementation
- `fleet_management.ipynb` - demonstration notebook
- `test_fleet.py` - automated unit tests
- `README.md` - documentation

## Run the Notebook

Open `fleet_management.ipynb` in VS Code, Jupyter Notebook, or JupyterLab and choose **Run All**.

## Run the Tests

```bash
python -m unittest -v test_fleet.py
```

## GitHub Repository

Replace this placeholder after uploading the project:

https://github.com/Ritesh0056/AIM-401-week-5-assignment