"""
Завдання 2: Рекурсивна генерація фракталу "Сніжинка Коха"
"""

import sys
import matplotlib.pyplot as plt
import numpy as np
from colorama import Fore, init

# Ініціалізація colorama для кольорового виводу
init(autoreset=True)


def koch_curve(start, end, level):
    """
    Рекурсивна функція для генерації точок кривої Коха.
    
    Args:
        start: початкова точка (x, y)
        end: кінцева точка (x, y)
        level: рівень рекурсії (0 - проста лінія)
    
    Returns:
        list: список точок кривої
    """
    if level == 0:
        # Базовий випадок: повертаємо початкову та кінцеву точки
        return [start, end]
    
    # Розпаковуємо координати
    x1, y1 = start
    x2, y2 = end
    
    # Обчислюємо 3 ключові точки для поділу лінії
    # Точка на 1/3 відстані
    p1 = ((2*x1 + x2)/3, (2*y1 + y2)/3)
    
    # Точка на 2/3 відстані
    p3 = ((x1 + 2*x2)/3, (y1 + 2*y2)/3)
    
    # Середня точка - вершина "горба"
    # Використовуємо поворот на -60 градусів
    dx = p3[0] - p1[0]
    dy = p3[1] - p1[1]
    angle = -np.pi/3  # -60 градусів
    
    p2 = (
        p1[0] + dx*np.cos(angle) - dy*np.sin(angle),
        p1[1] + dx*np.sin(angle) + dy*np.cos(angle)
    )
    
    # Рекурсивно генеруємо точки для кожного з 4 нових сегментів
    points = []
    points.extend(koch_curve(start, p1, level-1)[:-1])  # start -> p1
    points.extend(koch_curve(p1, p2, level-1)[:-1])     # p1 -> p2
    points.extend(koch_curve(p2, p3, level-1)[:-1])     # p2 -> p3
    points.extend(koch_curve(p3, end, level-1))         # p3 -> end
    
    return points


def draw_koch_snowflake(level=3):
    """
    Малює повну сніжинку Коха (три криві Коха у формі трикутника).
    
    Args:
        level: рівень рекурсії (за замовчуванням 3)
    """
    # Створюємо фігуру для малювання
    fig, ax = plt.subplots(figsize=(8, 8))
    
    # Визначаємо вершини рівностороннього трикутника
    size = 2
    height = size * np.sqrt(3) / 2
    vertices = [
        (-size/2, -height/3),    # Ліва вершина
        (size/2, -height/3),     # Права вершина
        (0, 2*height/3)          # Верхня вершина
    ]
    
    # Генеруємо точки для кожної сторони трикутника
    all_points = []
    for i in range(3):
        start = vertices[i]
        end = vertices[(i+1) % 3]
        points = koch_curve(start, end, level)
        # Пропускаємо останню точку, щоб уникнути дублювання
        all_points.extend(points[:-1])
    
    # Замикаємо фігуру
    all_points.append(all_points[0])
    
    # Розділяємо на x та y координати
    x_coords = [p[0] for p in all_points]
    y_coords = [p[1] for p in all_points]
    
    # Малюємо сніжинку
    ax.plot(x_coords, y_coords, 'b-', linewidth=1.5)
    ax.fill(x_coords, y_coords, color='lightblue', alpha=0.3)
    
    # Налаштування графіка
    ax.set_aspect('equal')
    ax.set_title(f'Сніжинка Коха (рівень {level})', fontsize=16, fontweight='bold')
    ax.grid(True, alpha=0.3)
    ax.set_xlabel('X', fontsize=12)
    ax.set_ylabel('Y', fontsize=12)
    
    # Встановлюємо межі з невеликим відступом
    margin = 0.3
    ax.set_xlim(-size/2 - margin, size/2 + margin)
    ax.set_ylim(-size/2 - margin, size/2 + margin)
    
    plt.tight_layout()
    plt.show()
    
    # Виводимо статистику
    print(f"\n{Fore.GREEN}✓ Сніжинка Коха намальована успішно!")
    print(f"{Fore.CYAN}Рівень рекурсії: {level}")
    print(f"{Fore.CYAN}Кількість точок: {len(all_points)}")
    print(f"{Fore.CYAN}Кількість сегментів: {3 * 4**level}")


def main():
    """
    Головна функція для запуску програми.
    """
    print(f"\n{Fore.CYAN}{'='*50}")
    print(f"{Fore.CYAN}Фрактал 'Сніжинка Коха'")
    print(f"{Fore.CYAN}{'='*50}\n")
    
    # Отримуємо рівень рекурсії
    if len(sys.argv) > 1:
        try:
            level = int(sys.argv[1])
            if not 0 <= level <= 7:
                raise ValueError("Рівень має бути від 0 до 7")
        except ValueError as e:
            print(f"{Fore.RED}Помилка: {e}")
            level = 3
            print(f"{Fore.YELLOW}Використовую рівень за замовчуванням: {level}")
    else:
        # Запитуємо у користувача
        while True:
            try:
                level = input(f"{Fore.CYAN}Введіть рівень рекурсії (0-7, Enter для 3): ")
                if not level:
                    level = 3
                    break
                level = int(level)
                if 0 <= level <= 7:
                    break
                print(f"{Fore.RED}Рівень має бути від 0 до 7")
            except ValueError:
                print(f"{Fore.RED}Введіть ціле число")
            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}Вихід...")
                return 1
    
    # Малюємо сніжинку
    print(f"\n{Fore.CYAN}Малювання сніжинки з рівнем {level}...")
    try:
        draw_koch_snowflake(level)
        return 0
    except Exception as e:
        print(f"{Fore.RED}Помилка: {e}")
        return 1


# Функції для виклику з main.py
def run_task2(level=None):
    """Запуск з main.py з вказаним рівнем."""
    if level is not None:
        sys.argv = ['task2.py', str(level)]
    return main()


def demo_snowflake(level=3):
    """Демонстраційна функція."""
    print(f"\n{Fore.CYAN}Демонстрація сніжинки Коха (рівень {level})...")
    draw_koch_snowflake(level)


if __name__ == "__main__":
    sys.exit(main())
    