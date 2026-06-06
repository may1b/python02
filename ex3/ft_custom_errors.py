class GardenError(Exception):
    def __init__(self, message="Unknown garden error"):
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message="Unknown plant error"):
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message="Unknown water error"):
        super().__init__(message)


def test_plant_error():
    raise PlantError("The tomato plant is wilting!")


def test_water_error():
    raise WaterError("Not enough water in the tank!")


def demo():
    print("=== Custom Garden Errors Demo ===")

    print("\nTesting PlantError...")
    try:
        test_plant_error()
    except PlantError as err:
        print(f"Caught PlantError: {err}")

    print("\nTesting WaterError...")
    try:
        test_water_error()
    except WaterError as err:
        print(f"Caught WaterError: {err}")

    print("\nTesting catching all garden errors...")
    for func in [test_plant_error, test_water_error]:
        try:
            func()
        except GardenError as err:
            print(f"Caught GardenError: {err}")

    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    demo()
