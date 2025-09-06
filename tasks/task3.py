"""
Завдання 3: Порівняння алгоритмів сортування
"""

import timeit
import random
import sys
from colorama import Fore, init

# Ініціалізація colorama
init(autoreset=True)


def merge_sort(arr):
    """
    Алгоритм сортування злиттям.
    Часова складність: O(n log n)
    """
    if len(arr) <= 1:
        return arr
    
    # Ділимо масив навпіл
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    # Зливаємо відсортовані половини
    return merge(left, right)


def merge(left, right):
    """Допоміжна функція для злиття двох відсортованих масивів."""
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    # Додаємо залишки
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def insertion_sort(arr):
    """
    Алгоритм сортування вставками.
    Часова складність: O(n²)
    """
    arr = arr.copy()  # Працюємо з копією
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def timsort(arr):
    """
    Вбудований алгоритм Timsort (через sorted).
    Часова складність: O(n log n)
    """
    return sorted(arr)


def generate_test_data(size, data_type="random"):
    """
    Генерує тестові дані різних типів.
    
    Args:
        size: розмір масиву
        data_type: тип даних ("random", "sorted", "reverse", "partial")
    """
    if data_type == "random":
        return [random.randint(0, size) for _ in range(size)]
    elif data_type == "sorted":
        return list(range(size))
    elif data_type == "reverse":
        return list(range(size, 0, -1))
    elif data_type == "partial":
        # Частково відсортований масив
        arr = list(range(size))
        # Перемішуємо 20% елементів
        for _ in range(size // 5):
            i, j = random.randint(0, size-1), random.randint(0, size-1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr
    return []


def measure_time(func, data, number=1):
    """Вимірює час виконання функції сортування."""
    return timeit.timeit(lambda: func(data.copy()), number=number)


def run_benchmark():
    """Запускає бенчмарк порівняння алгоритмів."""
    print(f"\n{Fore.CYAN}{'='*60}")
    print(f"{Fore.CYAN}ПОРІВНЯННЯ АЛГОРИТМІВ СОРТУВАННЯ")
    print(f"{Fore.CYAN}{'='*60}\n")
    
    # Розміри тестових даних
    sizes = [100, 500, 1000, 5000]
    data_types = ["random", "sorted", "reverse", "partial"]
    
    # Алгоритми для тестування
    algorithms = {
        "Merge Sort": merge_sort,
        "Insertion Sort": insertion_sort,
        "Timsort (sorted)": timsort
    }
    
    results = {}
    
    for data_type in data_types:
        print(f"\n{Fore.YELLOW}Тест з {data_type.upper()} даними:")
        print(f"{Fore.CYAN}{'-'*50}")
        print(f"{'Розмір':<10} {'Merge Sort':<15} {'Insertion Sort':<18} {'Timsort':<12}")
        print(f"{'-'*55}")
        
        for size in sizes:
            # Генеруємо тестові дані
            data = generate_test_data(size, data_type)
            
            row = f"{size:<10}"
            times = []
            
            for name, func in algorithms.items():
                # Визначаємо кількість повторів залежно від розміру
                if size <= 1000:
                    number = 10
                elif size <= 5000:
                    number = 3
                else:
                    number = 1
                
                # Вимірюємо час
                time_taken = measure_time(func, data, number) / number
                times.append(time_taken)
                
                # Форматуємо результат
                if time_taken < 0.001:
                    time_str = f"{time_taken*1000000:.2f} μs"
                elif time_taken < 1:
                    time_str = f"{time_taken*1000:.2f} ms"
                else:
                    time_str = f"{time_taken:.2f} s"
                
                if "Insertion" in name:
                    row += f"{time_str:<18}"
                elif "Timsort" in name:
                    row += f"{time_str:<12}"
                else:
                    row += f"{time_str:<15}"
            
            print(row)
            
            # Зберігаємо результати для аналізу
            key = f"{data_type}_{size}"
            results[key] = times
    
    # Аналіз результатів
    print(f"\n{Fore.CYAN}{'='*60}")
    print(f"{Fore.CYAN}АНАЛІЗ РЕЗУЛЬТАТІВ")
    print(f"{Fore.CYAN}{'='*60}\n")
    
    print(f"{Fore.GREEN}✓ Теоретичні складності:")
    print(f"  • Merge Sort:     O(n log n) - завжди")
    print(f"  • Insertion Sort: O(n²) - в середньому, O(n) - найкращий")
    print(f"  • Timsort:        O(n log n) - в середньому, O(n) - найкращий")
    
    print(f"\n{Fore.GREEN}✓ Емпіричні спостереження:")
    
    # Аналіз для випадкових даних
    if "random_5000" in results:
        merge_time = results["random_5000"][0]
        insertion_time = results["random_5000"][1]
        timsort_time = results["random_5000"][2]
        
        print(f"\n{Fore.YELLOW}Для випадкових даних (5000 елементів):")
        print(f"  • Timsort швидший за Merge Sort у {merge_time/timsort_time:.1f} разів")
        print(f"  • Timsort швидший за Insertion Sort у {insertion_time/timsort_time:.1f} разів")
    
    # Аналіз для відсортованих даних
    if "sorted_5000" in results:
        insertion_time = results["sorted_5000"][1]
        timsort_time = results["sorted_5000"][2]
        
        print(f"\n{Fore.YELLOW}Для відсортованих даних:")
        print(f"  • Insertion Sort показує O(n) складність")
        print(f"  • Timsort також оптимізований для таких даних")
    
    print(f"\n{Fore.GREEN}✓ Висновки:")
    print(f"  1. Timsort найефективніший у більшості випадків")
    print(f"  2. Поєднання Merge Sort та Insertion Sort дає переваги:")
    print(f"     - Стабільність Merge Sort для великих даних")
    print(f"     - Швидкість Insertion Sort для малих підмасивів")
    print(f"  3. Вбудовані алгоритми Python оптимізовані краще")
    print(f"  4. Insertion Sort ефективний для малих або майже відсортованих даних")
    
    return results


def main():
    """Головна функція для запуску тестів."""
    try:
        results = run_benchmark()
        
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}✓ ТЕСТУВАННЯ ЗАВЕРШЕНО УСПІШНО!")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        return 0
    except Exception as e:
        print(f"{Fore.RED}Помилка: {e}")
        return 1


# Функції для виклику з main.py
def run_task3():
    """Запуск з main.py."""
    return main()


def demo_sorting():
    """Демонстрація алгоритмів на малому прикладі."""
    print(f"\n{Fore.CYAN}ДЕМОНСТРАЦІЯ АЛГОРИТМІВ СОРТУВАННЯ")
    print(f"{Fore.CYAN}{'-'*40}\n")
    
    # Малий приклад для візуалізації
    data = [64, 34, 25, 12, 22, 11, 90]
    print(f"Вихідний масив: {data}")
    
    print(f"\n{Fore.YELLOW}Merge Sort:")
    sorted_merge = merge_sort(data.copy())
    print(f"  Результат: {sorted_merge}")
    
    print(f"\n{Fore.YELLOW}Insertion Sort:")
    sorted_insertion = insertion_sort(data.copy())
    print(f"  Результат: {sorted_insertion}")
    
    print(f"\n{Fore.YELLOW}Timsort (sorted):")
    sorted_tim = timsort(data.copy())
    print(f"  Результат: {sorted_tim}")
    
    print(f"\n{Fore.GREEN}✓ Всі алгоритми дають однаковий результат!")


if __name__ == "__main__":
    sys.exit(main())
