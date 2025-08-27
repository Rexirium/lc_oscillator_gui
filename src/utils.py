def validate_positive_float(value):
    try:
        float_value = float(value)
        if float_value <= 0:
            raise ValueError("Value must be a positive float.")
        return float_value
    except ValueError:
        raise ValueError("Invalid input. Please enter a positive float.")

def format_results(voltage, current, time):
    return f"Voltage: {voltage:.2f} V, Current: {current:.2f} A, Time: {time:.2f} ms"