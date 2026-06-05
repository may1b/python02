def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature ===\n")

    valid_input = "25"
    print(f"Input data is '{valid_input}'")
    temperature = input_temperature(valid_input)
    print(f"Temperature is now {temperature}°C\n")

    invalid_input = "abc"
    print(f"Input data is '{invalid_input}'")
    try:
        input_temperature(invalid_input)
    except Exception as err:
        print(f"Caught input_temperature error: {err}\n")

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
