"""
Basketball Players - Height and Weight Visualization
Demonstrates data generation, rounding, and scatter plot creation
"""

import matplotlib.pyplot as plt
import numpy as np

# Генеруємо випадкові числа з нормального розподілу ваг баскетболістів
# Generate random numbers from normal distribution for basketball players' weights
height_basketball_players = np.random.normal(200, 10, 200)

# Генеруємо випадкові числа з нормального розподілу ваг баскетболістів
# Generate random numbers from normal distribution for basketball players' weights
weight_basketball_players = np.random.normal(100, 5, 200)

# Генеруємо випадкові числа з нормального розподілу ваг баскетболістів
# Generate random numbers from normal distribution for basketball players' weights
height_basketball_players = list(map(int, np.round(height_basketball_players)))
weight_basketball_players = list(map(int, np.round(weight_basketball_players)))

# Округлюємо до найближчих цілих значень
# Round to nearest integer values
print(height_basketball_players)
print(weight_basketball_players)

# Побудова графіку
# Building the graph

# Імпорт бібліотеки для малювання графіків
# Import library for drawing graphs
# (already imported at top)

# Визначення координат точок для баскетболістів
# Define coordinate points for basketball players
x = height_basketball_players
y = weight_basketball_players

# Візуалізація графіка баскетболістів
# Visualization of basketball players' graph
plt.scatter(x, y, color="blue", marker="o")  # o - маркер, можна вибрати інший
# o - marker, you can choose another

# Створення графіка баскетболістів
# Creating basketball players' graph
plt.xlabel("Зріст")  # Height

# Додавання підписів до осей
# Adding labels to axes
plt.ylabel("Вага")  # Weight

# Додавання заголовку
# Adding title
plt.title("Баскетболісти")  # Basketball Players

# Додавання сітки
# Adding grid
plt.grid()

# Показати сітку
# Show grid
plt.show()

# Відображення графіка
# Display the graph
