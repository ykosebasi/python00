def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    type = seed_type.capitalize()
    if unit == "packets":
        print(f"{type} seeds: " f"{quantity} {unit} available")
    elif unit == "grams":
        print(f"{type} seeds: " f"{quantity} {unit} total")
    elif unit == "area":
        print(f"{type} seeds: covers {quantity} square meters")
    else:
        print("Unknown unit type")
