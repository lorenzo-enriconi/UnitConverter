def farenheit_to_celsius(farenheit):
    return (farenheit - 32) * 5.0/9.0

def farenheit_to_kelvin(farenheit):
    return (farenheit - 32) * 5.0/9.0 + 273.15

def celsius_to_farenheit(celsius):
    return celsius * 9.0/5.0 + 32

def celsius_to_kelvin(celsius):
    return celsius + 273.15

def kelvin_to_celsius(kelvin):
    return kelvin - 273.15

def kelvin_to_farenheit(kelvin):
    return (kelvin - 273.15) * 9.0/5.0 + 32