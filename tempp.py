temp_c = float(input("Enter temperature in °C: "))

# Determine the temperature status
if temp_c < 20:
    status = "Cold"
elif 20 <= temp_c <= 30:
    status = "Normal"
else:
    status = "Hot"

# Display the result
print("Temperature:", temp_c, "°C")
print("Status:", status)



