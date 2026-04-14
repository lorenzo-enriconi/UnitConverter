import length_converter

def length(from_unit, to_unit, value):
    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()

    try:
        match from_unit:
            case "milimeters":
                match to_unit:
                    case "centimeters":
                        result = length_converter.milimeters_to_centimeters(value)
                    case "meters":
                        result = length_converter.milimeters_to_meters(value)
                    case "kilometers":
                        result = length_converter.milimeters_to_kilometers(value)
                    case "inches":
                        result = length_converter.milimeters_to_inches(value)
                    case "feet":
                        result = length_converter.milimeters_to_feet(value)
                    case "yards":
                        result = length_converter.milimeters_to_yards(value)
                    case "miles":
                        result = length_converter.milimeters_to_miles(value)
                    case "milimeters":
                        result = value
                    case _:
                        raise ValueError(f"Invalid length unit to convert to: '{to_unit}'")
            case "centimeters":
                match to_unit:
                    case "milimeters":
                        result = length_converter.centimeters_to_milimeters(value)
                    case "meters":
                        result = length_converter.centimeters_to_meters(value)
                    case "kilometers":
                        result = length_converter.centimeters_to_kilometers(value)
                    case "inches":
                        result = length_converter.centimeters_to_inches(value)
                    case "feet":
                        result = length_converter.centimeters_to_feet(value)
                    case "yards":
                        result = length_converter.centimeters_to_yards(value)
                    case "miles":
                        result = length_converter.centimeters_to_miles(value)
                    case "centimeters":
                        result = value
                    case _:
                        raise ValueError(f"Invalid length unit to convert to: '{to_unit}'")
            case "meters":
                match to_unit:
                    case "milimeters":
                        result = length_converter.meters_to_milimeters(value)
                    case "centimeters":
                        result = length_converter.meters_to_centimeters(value)
                    case "kilometers":
                        result = length_converter.meters_to_kilometers(value)
                    case "inches":
                        result = length_converter.meters_to_inches(value)
                    case "feet":
                        result = length_converter.meters_to_feet(value)
                    case "yards":
                        result = length_converter.meters_to_yards(value)
                    case "miles":
                        result = length_converter.meters_to_miles(value)
                    case "meters":
                        result = value
                    case _:
                        raise ValueError(f"Invalid length unit to convert to: '{to_unit}'")
            case "kilometers":
                match to_unit:
                    case "milimeters":
                        result = length_converter.kilometers_to_milimeters(value)
                    case "centimeters":
                        result = length_converter.kilometers_to_centimeters(value)
                    case "meters":
                        result = length_converter.kilometers_to_meters(value)
                    case "inches":
                        result = length_converter.kilometers_to_inches(value)
                    case "feet":    
                        result = length_converter.kilometers_to_feet(value)
                    case "yards":
                        result = length_converter.kilometers_to_yards(value)
                    case "miles":
                        result = length_converter.kilometers_to_miles(value)
                    case "kilometers":
                        result = value
                    case _:
                        raise ValueError(f"Invalid length unit to convert to: '{to_unit}'")
            case "inches":
                match to_unit:
                    case "milimeters":
                        result = length_converter.inches_to_milimeters(value)
                    case "centimeters":
                        result = length_converter.inches_to_centimeters(value)
                    case "meters":
                        result = length_converter.inches_to_meters(value)
                    case "kilometers":
                        result = length_converter.inches_to_kilometers(value)
                    case "feet":
                        result = length_converter.inches_to_feet(value)
                    case "yards":
                        result = length_converter.inches_to_yards(value)
                    case "miles":
                        result = length_converter.inches_to_miles(value)
                    case "inches":
                        result = value
                    case _:
                        raise ValueError(f"Invalid length unit to convert to: '{to_unit}'")
            case "feet":
                match to_unit:
                    case "milimeters":
                        result = length_converter.feet_to_milimeters(value)
                    case "centimeters":
                        result = length_converter.feet_to_centimeters(value)
                    case "meters":
                        result = length_converter.feet_to_meters(value)
                    case "kilometers":
                        result = length_converter.feet_to_kilometers(value)
                    case "inches":
                        result = length_converter.feet_to_inches(value)
                    case "yards":
                        result = length_converter.feet_to_yards(value)
                    case "miles":
                        result = length_converter.feet_to_miles(value)
                    case "feet":
                        result = value
                    case _:
                        raise ValueError(f"Invalid length unit to convert to: '{to_unit}'")
            case "yards":
                match to_unit:
                    case "milimeters":
                        result = length_converter.yards_to_milimeters(value)
                    case "centimeters":
                        result = length_converter.yards_to_centimeters(value)
                    case "meters":
                        result = length_converter.yards_to_meters(value)
                    case "kilometers":
                        result = length_converter.yards_to_kilometers(value)
                    case "inches":
                        result = length_converter.yards_to_inches(value)
                    case "feet":
                        result = length_converter.yards_to_feet(value)
                    case "miles":
                        result = length_converter.yards_to_miles(value)
                    case "yards":
                        result = value
                    case _:
                        raise ValueError(f"Invalid length unit to convert to: '{to_unit}'")
            case "miles":
                match to_unit:
                    case "milimeters":
                        result = length_converter.miles_to_milimeters(value)
                    case "centimeters":
                        result = length_converter.miles_to_centimeters(value)
                    case "meters":
                        result = length_converter.miles_to_meters(value)
                    case "kilometers":
                        result = length_converter.miles_to_kilometers(value)
                    case "inches":
                        result = length_converter.miles_to_inches(value)
                    case "feet":
                        result = length_converter.miles_to_feet(value)
                    case "yards":
                        result = length_converter.miles_to_yards(value)
                    case "miles":
                        result = value
                    case _:
                        raise ValueError(f"Invalid length unit to convert to: '{to_unit}'")
            case _:
                raise ValueError(f"Invalid length unit from: '{from_unit}'")
    except TypeError as exc:
        raise ValueError("Length value must be numeric.") from exc

    return result 