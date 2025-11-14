import matplotlib.pyplot as plt
import pandas as pd


x = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
y = [23, 24, 24, 25, 27, 29, 31]

# plt.plot(x, y, marker='o', linestyle='-', color='b')
# plt.title("Temperature Variation Over a Week")
# plt.xlabel("Day of the Week")
# plt.ylabel("Temperature (°C)")
# plt.xticks(rotation=45)
# plt.show()


# Or combine pandas with matplotlib:

plt.figure(figsize=(10, 6))
plt.plot(x, y, marker='o', color='blue', linestyle='-')
plt.title("Temperature Variation Over a Week")
plt.xlabel("Day of the Week")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.show()
