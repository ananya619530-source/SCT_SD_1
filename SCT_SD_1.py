def celsius_to_fahrenheit(c):
    return(c*9/5)+32
def celsius_to_kelvin(c):
    return c+273.15
def fahrenheit_to_celsius(f):
    return(f-32)*5/9
def fahrenheit_to_kelvin(f):
    return(f-32)*5/9+273.15
def kelvin_to_celsius(k):
    return k-273.15
def kelvin_to_fahrenheit(k):
    return(k-273.15)*9/5+32
#Example
c=25
f=77
k=300
print("Celsius to Fahrenheit:",celsius_to_fahrenheit(c))
print("Celsius to kelvin:",celsius_to_kelvin(c))
print("Fahrenheit to Celsius:",fahrenheit_to_celsius(f))
print("Fahrenheit to Kelvin:",fahrenheit_to_kelvin(f))
print("Kelvin to Celsius:",kelvin_to_celsius(k))
print("Kelvin to  Fahrenheit:",kelvin_to_fahrenheit(k))

