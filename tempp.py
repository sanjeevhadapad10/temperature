temp_c = float(input("Enter temperature in °C: "))

# Determine the temperature status
if temp_c < 20:
    status = "Cold"
elif 20 <= temp_c <= 30:
    status = "Normal"
else:
    status = "Hot"

# Display the result
temp_f = (temp_c * 9/5) + 32

# Display the results
print("Temperature:", temp_c, "°C")
print("Status:", status)
print("Temperature in Fahrenheit:", temp_f, "°F")




