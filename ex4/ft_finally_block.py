class PlantError(Exception):
    pass


def water_plant(plant_name):
    if plant_name != plant_name.capitalize():
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
    print(f"Watering {plant_name}: [OK]")


def test_watering_system():
    print("=== Garden Watering System ===")
    print("Testing valid plants...")
    print("Opening watering system")
    try:
        for plant in ("Tomato", "Lettuce", "Carrots"):
            water_plant(plant)
    except PlantError as err:
        print(f"Caught PlantError: {err}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")

    print("Testing invalid plants...")
    print("Opening watering system")
    try:
        for plant in ("Tomato", "lettuce", "Carrots"):
            water_plant(plant)
    except PlantError as err:
        print(f"Caught PlantError: {err}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")


if __name__ == "__main__":
    test_watering_system()
    print("Cleanup always happens, even with errors!")
