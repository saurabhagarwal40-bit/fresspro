def calculate_cagr(beginning_value: float, ending_value: float, years: float) -> float:
    """Return the compound annual growth rate as a decimal."""
    if beginning_value <= 0:
        raise ValueError("beginning_value must be greater than 0")
    if ending_value < 0:
        raise ValueError("ending_value must not be negative")
    if years <= 0:
        raise ValueError("years must be greater than 0")

    return (ending_value / beginning_value) ** (1 / years) - 1


if __name__ == "__main__":
    try:
        beginning_value = float(input("Enter the first investment value: "))
        ending_value = float(input("Enter the final value: "))
        years = float(input("Enter the time period in years: "))
        cagr = calculate_cagr(beginning_value, ending_value, years)
        print(f"CAGR: {cagr:.2%}")
    except ValueError as error:
        print(f"Invalid input: {error}")

