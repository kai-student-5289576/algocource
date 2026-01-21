"""
Runners and Basketball Players Comparison
Interactive visualization with user input to determine athlete type
"""

import matplotlib.pyplot as plt
import numpy as np

if __name__ == '__main__':

    # Побудова графіку
    # Building the graph

    # Імпорт бібліотеки для малювання графіків
    # Import library for drawing graphs

    # Візначення координат точок для баскетболістів та бігунів та створення графіків
    # Define coordinate points for basketball players and runners and create graphs

    runner = "бігун."
    basketball = "баскетболіст"

    def type_of_sport(height: int, wight: int, do_print = False):
        typeOfSport = ""
        if (200 - height) ** 2 + (100 - wight) ** 2 < (170 - height) ** 2 + (70 - wight) ** 2:  # Це ще Піфагор знав :-)
            typeOfSport = basketball
        else:
            typeOfSport = runner

        if do_print:
            print(typeOfSport)

        return typeOfSport


    def createList():
        people = []
        for i in range(400):
            height = np.random.randint(150, 200)
            weight = np.random.randint(70, 150)
            typeOfSport = type_of_sport(height, weight)
            people.append((height, weight, typeOfSport))

        return people

    # Basketball players - blue dots
    players = createList()

    print(len(players))
    print(len(set(players)))

    Basketball = list(filter(lambda p: p[2] == basketball,  players))

    plt.scatter(
        list(map(lambda x: x[0], Basketball)),
        list(map(lambda x: x[1], Basketball)),
        color="blue",
        marker="o",
    )

    Runners = list(filter(lambda p: p[2] == runner,  players))
    # Runners - green dots
    plt.scatter(
        list(map(lambda x: x[0], Runners)),
        list(map(lambda x: x[1], Runners)),
        color="green",
        marker="o",
    )

    # Додавання підписів до осей
    # Adding labels to axes
    plt.xlabel("Зріст")  # Height
    plt.ylabel("Вага")  # Weight

    # Додавання заголовку
    # Adding title
    plt.title("Бігуни та баскетболісти")  # Runners and Basketball Players

    # Показати сітку
    # Show grid
    plt.grid()


    # Тестування
    # Testing

    # Get user input for height and weight
    x = int(input("Ваш зріст?"))  # Your height?
    y = int(input("А вага?"))  # And weight?

    # Plot the user's point in red with 'x' marker
    plt.scatter(x, y, color="red", marker="x")

    # Виведення червоної точки на графік
    # Display red point on graph

    # Determine if user is closer to basketball player or runner
    # Using distance formula to check which group the user belongs to
    type_of_sport(x,y, True)

    # Відображення графіка
    # Display the graph
    plt.show()

