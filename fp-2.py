import matplotlib.pyplot as plt
import numpy as np

def draw_branch(x, y, angle, length, depth, max_depth, ax):
    if depth > max_depth:
        return

    # Обчислюємо кінцеву точку гілки
    x_end = x + length * np.cos(angle)
    y_end = y + length * np.sin(angle)

    # Колір залежно від глибини
    if depth == max_depth:
        color = "green"  # Листя
    else:
        color = "#8B4513"  # Стовбур (коричневий)

    # Малюємо гілку
    ax.plot([x, x_end], [y, y_end], color=color, linewidth=1)

    # Нова довжина гілок
    new_length = length * 0.7

    # Рекурсія для двох нових гілок
    draw_branch(x_end, y_end, angle + np.pi / 6, new_length, depth + 1, max_depth, ax)
    draw_branch(x_end, y_end, angle - np.pi / 6, new_length, depth + 1, max_depth, ax)

def main():
    try:
        max_depth = int(input("Введіть рівень рекурсії (невід’ємне ціле число, наприклад, 9): "))
        if max_depth < 0:
            print("Рівень рекурсії не може бути від’ємним.")
            return
    except ValueError:
        print("Будь ласка, введіть ціле число.")
        return


    # Налаштування полотна
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_aspect('equal')
    ax.axis('off')

    # Початкові параметри
    start_x = 0
    start_y = -1
    start_length = 1
    start_angle = np.pi / 2  # вертикально вгору

    # Запуск малювання дерева
    draw_branch(start_x, start_y, start_angle, start_length, 0, max_depth, ax)

    plt.show()

main()
