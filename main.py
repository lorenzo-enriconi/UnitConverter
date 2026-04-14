import length_function
import temp_function
import weight_function

def main():
    print("Welcome to the Unit Converter!")
    print("Please select the type of conversion you want to perform:")
    print("1. Length")
    print("2. Temperature")
    print("3. Weight")
    
    try:
        option = int(input("Enter the number of your choice: ").strip())
        if option not in (1, 2, 3):
            raise ValueError("Option must be 1, 2, or 3.")

        from_unit = input("Enter the unit you want to convert from: ").strip().lower()
        to_unit = input("Enter the unit you want to convert to: ").strip().lower()
        value = float(input("Enter the value you want to convert: ").strip())

        if option == 1:
            result = length_function.length(from_unit, to_unit, value)
        elif option == 2:
            result = temp_function.temp(from_unit, to_unit, value)
        else:
            result = weight_function.weight(from_unit, to_unit, value)

        if result is None:
            print("Conversion could not be completed. Please check the units and try again.")
        else:
            print(f"{value} {from_unit} is equal to {result} {to_unit}")

    except ValueError as exc:
        print(f"Input error: {exc}")
    except Exception as exc:
        print(f"Unexpected error: {exc}")
        
if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Fatal error: {exc}")