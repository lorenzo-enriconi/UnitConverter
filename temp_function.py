import temp_converter

def temp(from_unit, to_unit, value):
    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()

    try:
        match from_unit:
            case "farenheit":
                match to_unit:
                    case "celsius":
                        result = temp_converter.farenheit_to_celsius(value)
                    case "kelvin":
                        result = temp_converter.farenheit_to_kelvin(value)
                    case "farenheit":
                        result = value
                    case _:
                        raise ValueError(f"Invalid temperature unit to convert to: '{to_unit}'")
            case "celsius":
                match to_unit:
                    case "farenheit":
                        result = temp_converter.celsius_to_farenheit(value)
                    case "kelvin":
                        result = temp_converter.celsius_to_kelvin(value)
                    case "celsius":
                        result = value
                    case _:
                        raise ValueError(f"Invalid temperature unit to convert to: '{to_unit}'")
            case "kelvin":
                match to_unit:
                    case "celsius":
                        result = temp_converter.kelvin_to_celsius(value)
                    case "farenheit":
                        result = temp_converter.kelvin_to_farenheit(value)
                    case "kelvin":
                        result = value
                    case _:
                        raise ValueError(f"Invalid temperature unit to convert to: '{to_unit}'")
            case _:
                raise ValueError(f"Invalid temperature unit from: '{from_unit}'")
    except TypeError as exc:
        raise ValueError("Temperature value must be numeric.") from exc

    return result