def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        x = 1 / 0
        print(x)
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        result = "plants: " + 42
        print(result)


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    for i in range(5):
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
            print("Operation completed successfully")
        except (ValueError, ZeroDivisionError,
                FileNotFoundError, TypeError) as e:
            error_type = type(e).__name__
            print(f"Caught {error_type}: {e}")
    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
