# Car Rental System

A command-line car rental management application built with Python, demonstrating object-oriented programming principles including inheritance, encapsulation, and polymorphism.

Built as coursework for the **Digital Application Development** module — MSc Artificial Intelligence and Data Analytics, Loughborough University London (November 2024).

---

## Features

- **Three car categories** — Hatchback, Sedan, SUV with tiered daily pricing
- **VIP customer tier** — Automatic detection with discounted flat rates via class inheritance
- **Dynamic pricing** — Rates adjust based on rental duration (under/over 7 days)
- **Admin panel** — Password-protected rental log access
- **Full rental lifecycle** — Availability inquiry → Rent → Bill → Return
- **Stock management** — Real-time inventory tracking across sessions

---

## Project Structure

```
car-rental-system/
├── main.py          # Entry point — menu loop and customer creation logic
├── rentalshop.py    # RentalShop class — stock, pricing, logging
├── customer.py      # Customer class — rent, return, bill, inquire
└── VIPcustomer.py   # VIPCustomer class — inherits Customer, overrides pricing
```

---

## OOP Design

| Class | Inherits | Responsibility |
|-------|----------|----------------|
| `RentalShop` | — | Manages stock, pricing, and rental logs |
| `Customer` | — | Handles rental actions for standard customers |
| `VIPCustomer` | `Customer` | Overrides `rent_car()` with VIP flat-rate pricing |

**Pricing table:**

| Car Type | Standard (< 7 days) | Standard (≥ 7 days) | VIP |
|----------|--------------------|--------------------|-----|
| Hatchback | £30/day | £25/day | £20/day |
| Sedan | £50/day | £45/day | £35/day |
| SUV | £100/day | £90/day | £80/day |

---

## How to Run

No external dependencies — standard Python 3 only.

```bash
git clone https://github.com/saisarantottempudi/car-rental-system.git
cd car-rental-system
python3 main.py
```

**Sample session:**
```
Welcome to the Car Rental System!

Enter your name: Sai Saran
You are a VIP customer! Enjoy exclusive rates.
Hey Sai Saran, Welcome to Car Rental Services! What are you looking for?

1. Inquire Car availability
2. Rent a Car
...
```

**Admin password:** `admin123`

---

## Skills Demonstrated

- Object-oriented design (classes, inheritance, method overriding)
- Encapsulation of business logic in dedicated classes
- Python built-ins: dictionaries, lists, f-strings, `next()` with default
- Input validation and graceful error handling
- Separation of concerns across multiple modules

---

## Context

Part of MSc coursework — module grade achieved: **100%**

**Degree:** MSc Artificial Intelligence and Data Analytics — Loughborough University London (Distinction, 2024–2025)
