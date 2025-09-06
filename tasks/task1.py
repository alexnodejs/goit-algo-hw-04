"""
Завдання 1: Рекурсивне копіювання та сортування файлів за розширенням
"""

import os
import shutil
import sys
from pathlib import Path
from colorama import Fore, Style, init

# Ініціалізація colorama для кольорового виводу
init(autoreset=True)


def parse_arguments():
    """
    Парсинг аргументів командного рядка.
    Повертає шлях до вихідної директорії та директорії призначення.
    """
    if len(sys.argv) < 2:
        print(f"{Fore.RED}Помилка: Не вказано шлях до вихідної директорії")
        print(f"{Fore.YELLOW}Використання: python task1.py <вихідна_директорія> [директорія_призначення]")
        sys.exit(1)
    
    source_dir = Path(sys.argv[1])
    
    # Перевірка існування вихідної директорії
    if not source_dir.exists():
        print(f"{Fore.RED}Помилка: Вихідна директорія '{source_dir}' не існує")
        sys.exit(1)
    
    if not source_dir.is_dir():
        print(f"{Fore.RED}Помилка: '{source_dir}' не є директорією")
        sys.exit(1)
    
    # Визначення директорії призначення (за замовчуванням 'dist')
    if len(sys.argv) >= 3:
        dest_dir = Path(sys.argv[2])
    else:
        dest_dir = Path('dist')
    
    return source_dir, dest_dir


def copy_files_recursively(source_dir, dest_dir, file_count=None):
    """
    Рекурсивно копіює файли з вихідної директорії до директорії призначення,
    сортуючи їх за розширенням.
    
    Args:
        source_dir: Path об'єкт вихідної директорії
        dest_dir: Path об'єкт директорії призначення
        file_count: Словник для підрахунку файлів за розширенням
    """
    if file_count is None:
        file_count = {}
    
    try:
        # Перебираємо всі елементи у директорії
        for item in source_dir.iterdir():
            try:
                if item.is_dir():
                    # Якщо елемент є директорією, рекурсивно викликаємо функцію
                    print(f"{Fore.CYAN}Обробка директорії: {item}")
                    copy_files_recursively(item, dest_dir, file_count)
                    
                elif item.is_file():
                    # Якщо елемент є файлом, копіюємо його
                    # Отримуємо розширення файлу
                    extension = item.suffix.lower()
                    if not extension:
                        extension = '.no_extension'
                    else:
                        extension = extension[1:]  # Видаляємо крапку
                    
                    # Створюємо піддиректорію для цього розширення
                    extension_dir = dest_dir / extension
                    extension_dir.mkdir(parents=True, exist_ok=True)
                    
                    # Копіюємо файл
                    dest_file = extension_dir / item.name
                    
                    # Якщо файл з такою назвою вже існує, додаємо суфікс
                    if dest_file.exists():
                        base_name = item.stem
                        suffix = item.suffix
                        counter = 1
                        while dest_file.exists():
                            dest_file = extension_dir / f"{base_name}_{counter}{suffix}"
                            counter += 1
                    
                    shutil.copy2(item, dest_file)
                    print(f"{Fore.GREEN}✓ Скопійовано: {item.name} -> {extension_dir.name}/{dest_file.name}")
                    
                    # Підрахунок файлів
                    if extension in file_count:
                        file_count[extension] += 1
                    else:
                        file_count[extension] = 1
                        
            except PermissionError as e:
                print(f"{Fore.RED}✗ Помилка доступу до {item}: {e}")
            except Exception as e:
                print(f"{Fore.RED}✗ Помилка при обробці {item}: {e}")
                
    except PermissionError as e:
        print(f"{Fore.RED}✗ Помилка доступу до директорії {source_dir}: {e}")
    except Exception as e:
        print(f"{Fore.RED}✗ Неочікувана помилка при обробці директорії {source_dir}: {e}")
    
    return file_count


def print_summary(file_count, dest_dir):
    """
    Виводить підсумок операції копіювання.
    """
    print(f"\n{Fore.CYAN}{'='*50}")
    print(f"{Fore.CYAN}Підсумок операції копіювання:")
    print(f"{Fore.CYAN}{'='*50}")
    
    if file_count:
        total_files = sum(file_count.values())
        print(f"{Fore.GREEN}Всього скопійовано файлів: {total_files}")
        print(f"{Fore.GREEN}Розподіл за розширеннями:")
        
        for ext, count in sorted(file_count.items()):
            print(f"  {Fore.YELLOW}{ext:15s}: {count} файл(ів)")
        
        print(f"\n{Fore.GREEN}Файли збережено в: {dest_dir.absolute()}")
    else:
        print(f"{Fore.YELLOW}Не знайдено файлів для копіювання")
    
    print(f"{Fore.CYAN}{'='*50}")


def main():
    """
    Головна функція для виконання завдання 1.
    """
    print(f"{Fore.CYAN}{'='*50}")
    print(f"{Fore.CYAN}Завдання 1: Рекурсивне копіювання та сортування файлів")
    print(f"{Fore.CYAN}{'='*50}\n")
    
    # Парсинг аргументів
    source_dir, dest_dir = parse_arguments()
    
    print(f"{Fore.YELLOW}Вихідна директорія: {source_dir.absolute()}")
    print(f"{Fore.YELLOW}Директорія призначення: {dest_dir.absolute()}\n")
    
    # Створюємо директорію призначення, якщо вона не існує
    try:
        dest_dir.mkdir(parents=True, exist_ok=True)
    except Exception as e:
        print(f"{Fore.RED}Помилка при створенні директорії призначення: {e}")
        return 1
    
    # Рекурсивне копіювання файлів
    print(f"{Fore.CYAN}Початок копіювання файлів...\n")
    file_count = copy_files_recursively(source_dir, dest_dir)
    
    # Виводимо підсумок
    print_summary(file_count, dest_dir)
    
    return 0


def run_task1(source_path=None, dest_path=None):
    """
    Функція для запуску завдання 1 з main.py.
    
    Args:
        source_path: Шлях до вихідної директорії (рядок або Path)
        dest_path: Шлях до директорії призначення (рядок або Path)
    
    Returns:
        0 при успішному виконанні, 1 при помилці
    """
    # Зберігаємо оригінальні аргументи
    original_argv = sys.argv.copy()
    
    try:
        # Формуємо аргументи для виклику
        sys.argv = ['task1.py']
        
        if source_path:
            sys.argv.append(str(source_path))
        else:
            print(f"{Fore.RED}Помилка: Не вказано шлях до вихідної директорії")
            return 1
        
        if dest_path:
            sys.argv.append(str(dest_path))
        
        # Викликаємо головну функцію
        return main()
        
    finally:
        # Відновлюємо оригінальні аргументи
        sys.argv = original_argv


if __name__ == "__main__":
    sys.exit(main())
