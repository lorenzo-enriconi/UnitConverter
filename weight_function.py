import weight_converter

def weight(from_unit, to_unit, value):
    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()

    try:
        match from_unit:
            case "miligram":
                match to_unit:
                    case "grams":
                        result = weight_converter.miligram_to_grams(value)
                    case "kilograms":
                        result = weight_converter.miligram_to_kilograms(value)
                    case "ounces":
                        result = weight_converter.miligrams_to_ounces(value)
                    case "pounds":
                        result = weight_converter.miligram_to_pounds(value)
                    case "miligram":
                        result = value
                    case _:
                        raise ValueError(f"Invalid weight unit to convert to: '{to_unit}'")
            case "grams":
                match to_unit:
                    case "miligram":
                        result = weight_converter.grams_to_miligram(value)
                    case "kilograms":
                        result = weight_converter.grams_to_kilograms(value)
                    case "ounces":
                        result = weight_converter.grams_to_ounces(value)
                    case "pounds":
                        result = weight_converter.grams_to_pounds(value)
                    case "grams":
                        result = value
                    case _:
                        raise ValueError(f"Invalid weight unit to convert to: '{to_unit}'")
            case "kilograms":
                match to_unit:
                    case "miligram":
                        result = weight_converter.kilograms_to_miligram(value)
                    case "grams":
                        result = weight_converter.kilograms_to_grams(value)
                    case "ounces":
                        result = weight_converter.kilograms_to_ounces(value)
                    case "pounds":
                        result = weight_converter.kilograms_to_pounds(value)
                    case "kilograms":
                        result = value
                    case _:
                        raise ValueError(f"Invalid weight unit to convert to: '{to_unit}'")
            case "ounces":
                match to_unit:
                    case "miligram":
                        result = weight_converter.ounces_to_miligram(value)
                    case "grams":
                        result = weight_converter.ounces_to_grams(value)
                    case "kilograms":
                        result = weight_converter.ounces_to_kilograms(value)
                    case "pounds":
                        result = weight_converter.ounces_to_pounds(value)
                    case "ounces":
                        result = value
                    case _:
                        raise ValueError(f"Invalid weight unit to convert to: '{to_unit}'")
            case "pounds":
                match to_unit:
                    case "miligram":
                        result = weight_converter.pounds_to_miligram(value)
                    case "grams":
                        result = weight_converter.pounds_to_grams(value)
                    case "kilograms":
                        result = weight_converter.pounds_to_kilograms(value)
                    case "ounces":
                        result = weight_converter.pounds_to_ounces(value)
                    case "pounds":
                        result = value
                    case _:
                        raise ValueError(f"Invalid weight unit to convert to: '{to_unit}'")
            case _:
                raise ValueError(f"Invalid weight unit from: '{from_unit}'")
    except TypeError as exc:
        raise ValueError("Weight value must be numeric.") from exc

    return result