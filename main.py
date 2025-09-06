"""
Головний модуль для виконання домашнього завдання 4
"""

import sys
import os
import tempfile
import shutil
from pathlib import Path
from colorama import Fore, Style, init

# Імпорт завдань
from tasks.task1 import run_task1
from tasks.task2 import run_task2, demo_snowflake
from tasks.task3 import run_task3, demo_sorting

# Ініціалізація colorama
init(autoreset=True)


def create_test_structure():
    """
    Створює тестову структуру файлів для перевірки завдання 1.
    """
    # Створюємо тимчасову директорію
    test_dir = Path("test_source")
    
    if test_dir.exists():
        shutil.rmtree(test_dir)
    
    test_dir.mkdir()
    
    # Створюємо просту тестову структуру з 3 файлами
    (test_dir / "document.txt").write_text("This is a text document")
    (test_dir / "script.py").write_text("print('Hello, World!')")
    (test_dir / "data.json").write_text('{"test": true, "value": 42}')
    
    return test_dir


def test_task1():
    """
    Тестує завдання 1: Рекурсивне копіювання та сортування файлів.
    """
    print(f"\n{Fore.MAGENTA}{'='*60}")
    print(f"{Fore.MAGENTA}ТЕСТУВАННЯ ЗАВДАННЯ 1")
    print(f"{Fore.MAGENTA}{'='*60}\n")
    
    # Створюємо тестову структуру
    print(f"{Fore.YELLOW}Створення тестової структури файлів...")
    test_source = create_test_structure()
    test_dest = Path("test_dist")
    
    # Видаляємо директорію призначення, якщо вона існує
    if test_dest.exists():
        shutil.rmtree(test_dest)
    
    print(f"{Fore.GREEN}✓ Тестова структура створена в '{test_source}'\n")
    
    # Виводимо структуру вихідної директорії
    print(f"{Fore.CYAN}Структура вихідної директорії:")
    print(f"{Fore.CYAN}{'-'*40}")
    
    def print_tree(path, prefix=""):
        """Рекурсивно виводить дерево директорій."""
        items = sorted(path.iterdir())
        for i, item in enumerate(items):
            is_last = i == len(items) - 1
            current_prefix = "└── " if is_last else "├── "
            print(f"{prefix}{current_prefix}{item.name}")
            
            if item.is_dir():
                extension_prefix = "    " if is_last else "│   "
                print_tree(item, prefix + extension_prefix)
    
    print_tree(test_source)
    print()
    
    # Запускаємо завдання 1
    print(f"{Fore.CYAN}Запуск завдання 1...")
    print(f"{Fore.CYAN}{'-'*40}\n")
    
    result = run_task1(test_source, test_dest)
    
    if result == 0:
        print(f"\n{Fore.GREEN}✓ Завдання 1 виконано успішно!")
        
        # Виводимо структуру результуючої директорії
        print(f"\n{Fore.CYAN}Структура директорії призначення (відсортована за розширеннями):")
        print(f"{Fore.CYAN}{'-'*40}")
        
        if test_dest.exists():
            print_tree(test_dest)
        
        # Перевіряємо результати
        print(f"\n{Fore.CYAN}Перевірка результатів:")
        print(f"{Fore.CYAN}{'-'*40}")
        
        extensions_found = []
        for subdir in test_dest.iterdir():
            if subdir.is_dir():
                extensions_found.append(subdir.name)
                file_count = len(list(subdir.glob("*")))
                print(f"{Fore.GREEN}✓ Директорія '{subdir.name}': {file_count} файл(ів)")
        
        print(f"\n{Fore.GREEN}✓ Всього створено {len(extensions_found)} директорій за розширеннями")
        
    else:
        print(f"\n{Fore.RED}✗ Завдання 1 завершилося з помилкою")
    
    # Запитуємо користувача про видалення тестових файлів
    print(f"\n{Fore.YELLOW}Тестові директорії створено: '{test_source}' та '{test_dest}'")
    
    return result


def test_task2():
    """
    Тестує завдання 2: Фрактал "Сніжинка Коха".
    """
    print(f"\n{Fore.MAGENTA}{'='*60}")
    print(f"{Fore.MAGENTA}ТЕСТУВАННЯ ЗАВДАННЯ 2")
    print(f"{Fore.MAGENTA}{'='*60}\n")
    
    print(f"{Fore.YELLOW}Демонстрація сніжинки Коха з рівнем 3")
    print(f"{Fore.CYAN}Закрийте вікно з графіком для продовження\n")
    
    try:
        demo_snowflake(3)
        print(f"\n{Fore.GREEN}✓ Тест завдання 2 пройшов успішно!")
        return 0
    except Exception as e:
        print(f"{Fore.RED}✗ Помилка при малюванні: {e}")
        return 1


def test_task3():
    """
    Тестує завдання 3: Порівняння алгоритмів сортування.
    """
    print(f"\n{Fore.MAGENTA}{'='*60}")
    print(f"{Fore.MAGENTA}ТЕСТУВАННЯ ЗАВДАННЯ 3")
    print(f"{Fore.MAGENTA}{'='*60}\n")
    
    print(f"{Fore.YELLOW}Демонстрація алгоритмів на малому масиві...")
    demo_sorting()
    
    print(f"\n{Fore.YELLOW}Запуск повного бенчмарку...")
    print(f"{Fore.CYAN}Це може зайняти кілька секунд...\n")
    
    result = run_task3()
    
    if result == 0:
        print(f"\n{Fore.GREEN}✓ Тест завдання 3 пройшов успішно!")
    else:
        print(f"\n{Fore.RED}✗ Тест завдання 3 завершився з помилкою")
    
    return result


def cleanup_test_files():
    """
    Видаляє тестові файли та директорії.
    """
    test_dirs = [Path("test_source"), Path("test_dist"), Path("dist")]
    
    for test_dir in test_dirs:
        if test_dir.exists():
            try:
                shutil.rmtree(test_dir)
                print(f"{Fore.GREEN}✓ Видалено: {test_dir}")
            except Exception as e:
                print(f"{Fore.RED}✗ Помилка при видаленні {test_dir}: {e}")


def main():
    """
    Головна функція для запуску та тестування завдань.
    """
    print(f"\n{Fore.CYAN}{'='*60}")
    print(f"{Fore.CYAN}ДОМАШНЄ ЗАВДАННЯ 4 - РЕКУРСІЯ ТА АЛГОРИТМИ")
    print(f"{Fore.CYAN}{'='*60}")
    
    # Меню вибору
    while True:
        print(f"\n{Fore.YELLOW}Оберіть дію:")
        print(f"{Fore.CYAN}--- Завдання 1: Рекурсивне копіювання файлів ---")
        print(f"{Fore.WHITE}1. Тестувати завдання 1")
        print(f"{Fore.WHITE}2. Запустити завдання 1 з власними параметрами")
        print(f"{Fore.CYAN}--- Завдання 2: Фрактал 'Сніжинка Коха' ---")
        print(f"{Fore.WHITE}3. Тестувати завдання 2 (демо)")
        print(f"{Fore.WHITE}4. Запустити завдання 2 з власним рівнем рекурсії")
        print(f"{Fore.CYAN}--- Завдання 3: Порівняння алгоритмів сортування ---")
        print(f"{Fore.WHITE}5. Тестувати завдання 3 (повний бенчмарк)")
        print(f"{Fore.WHITE}6. Демонстрація алгоритмів на малому масиві")
        print(f"{Fore.CYAN}--- Інше ---")
        print(f"{Fore.WHITE}7. Очистити тестові файли")
        print(f"{Fore.WHITE}0. Вийти")
        
        try:
            choice = input(f"\n{Fore.CYAN}Ваш вибір: {Style.RESET_ALL}")
            
            if choice == "1":
                test_task1()
                
            elif choice == "2":
                source = input(f"{Fore.CYAN}Введіть шлях до вихідної директорії: {Style.RESET_ALL}")
                dest = input(f"{Fore.CYAN}Введіть шлях до директорії призначення (Enter для 'dist'): {Style.RESET_ALL}")
                
                if not source:
                    print(f"{Fore.RED}Помилка: Необхідно вказати вихідну директорію")
                    continue
                
                source_path = Path(source)
                dest_path = Path(dest) if dest else Path("dist")
                
                if not source_path.exists():
                    print(f"{Fore.RED}Помилка: Директорія '{source_path}' не існує")
                    continue
                
                result = run_task1(source_path, dest_path)
                if result == 0:
                    print(f"\n{Fore.GREEN}✓ Завдання виконано успішно!")
                else:
                    print(f"\n{Fore.RED}✗ Завдання завершилося з помилкою")
                    
            elif choice == "3":
                test_task2()
                
            elif choice == "4":
                try:
                    level = input(f"{Fore.CYAN}Введіть рівень рекурсії (0-7, рекомендовано 3-5): {Style.RESET_ALL}")
                    level = int(level)
                    
                    if not 0 <= level <= 7:
                        print(f"{Fore.RED}Помилка: Рівень має бути від 0 до 7")
                        continue
                    
                    result = run_task2(level)
                    if result == 0:
                        print(f"\n{Fore.GREEN}✓ Завдання виконано успішно!")
                    else:
                        print(f"\n{Fore.RED}✗ Завдання завершилося з помилкою")
                        
                except ValueError:
                    print(f"{Fore.RED}Помилка: Введіть ціле число")
                except KeyboardInterrupt:
                    print(f"\n{Fore.YELLOW}Операцію скасовано")
                    
            elif choice == "5":
                test_task3()
                
            elif choice == "6":
                print()
                demo_sorting()
                
            elif choice == "7":
                print(f"\n{Fore.YELLOW}Видалення тестових файлів...")
                cleanup_test_files()
                print(f"{Fore.GREEN}✓ Очищення завершено")
                
            elif choice == "0":
                print(f"\n{Fore.CYAN}До побачення!")
                break
                
            else:
                print(f"{Fore.RED}Невірний вибір. Спробуйте ще раз.")
                
        except KeyboardInterrupt:
            print(f"\n\n{Fore.YELLOW}Програму перервано користувачем")
            break
        except Exception as e:
            print(f"{Fore.RED}Помилка: {e}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())