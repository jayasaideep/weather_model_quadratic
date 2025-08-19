# plot_quadratic_weather.py
import matplotlib.pyplot as plt
import numpy as np

default_a = -0.2
default_b = 1.5
default_c = 24

plot_multiple = True
input_file = "inputs_multiple.txt"

def quadratic_weather_model(t, a, b, c):
    return a * t**2 + b * t + c

t_values = np.linspace(0, 24, 240)

plt.figure(figsize=(10, 6))

if plot_multiple:
    try:
        with open(input_file, "r") as f:
            for i, line in enumerate(f):
                a, b, c, _ = map(float, line.strip().split())
                T_values = quadratic_weather_model(t_values, a, b, c)
                plt.plot(t_values, T_values, label=f"Model {i+1}: {a}·t² + {b}·t + {c}")
    except FileNotFoundError:
        print(f"Error: '{input_file}' not found.")
        exit(1)
else:
    T_values = quadratic_weather_model(t_values, default_a, default_b, default_c)
    plt.plot(t_values, T_values,
             label=f"T(t) = {default_a}·t² + {default_b}·t + {default_c}",
             color='blue', linewidth=2)

    key_hours = [0, 6, 12, 18, 24]
    key_temps = [quadratic_weather_model(t, default_a, default_b, default_c) for t in key_hours]
    plt.scatter(key_hours, key_temps, color='red', zorder=5)
    for t, T in zip(key_hours, key_temps):
        plt.text(t, T + 0.5, f"{T:.1f}°C", ha='center')

plt.title("Predicted Temperature Over Time (Quadratic Model)")
plt.xlabel("Time (hours)")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
