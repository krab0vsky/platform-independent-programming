# Лабораторная работа №2

from pathlib import Path
import datetime

# Папка и файл для записей
data_folder = Path(__file__).parent / "data"
data_file = data_folder / "journal.txt"

# Создаем папку и файл если их нет
data_folder.mkdir(exist_ok=True)
if not data_file.exists():
    data_file.touch()

# Проверка даты
def check_date(date_str):
    try:
        datetime.datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except:
        return False

# Проверка оценки
def check_rating(rating_str):
    try:
        rating = int(rating_str)
        if 1 <= rating <= 10:
            return True, rating
        else:
            return False, None
    except:
        return False, None

# Добавление записи
def add_record():
    print("\n--- Добавление новой записи ---")
    
    while True:
        date = input("Введите дату (ГГГГ-ММ-ДД): ").strip()
        if check_date(date):
            break
        print("Ошибка! Формат: ГГГГ-ММ-ДД")
    
    text = input("Введите текст наблюдения: ").strip()
    if text == "":
        text = "Без описания"
    
    while True:
        rating_str = input("Введите оценку (1-10): ").strip()
        ok, rating = check_rating(rating_str)
        if ok:
            break
        print("Ошибка! Число от 1 до 10")
    
    with open(data_file, "a", encoding="utf-8") as f:
        f.write(f"{date} | {rating} | {text}\n")
    
    print("\nЗапись добавлена!")

# Показать все записи
def show_records():
    print("\n--- Все записи ---")
    
    if not data_file.exists() or data_file.stat().st_size == 0:
        print("Журнал пуст")
        return
    
    records = []
    with open(data_file, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            parts = line.split(" | ")
            if len(parts) == 3:
                date, rating, text = parts
                records.append((date, int(rating), text))
    
    if len(records) == 0:
        print("Журнал пуст")
        return
    
    # Считаем самую длинную строку текста
    max_len = 0
    for date, rating, text in records:
        if len(text) > max_len:
            max_len = len(text)
    
    # Ширина таблицы зависит от текста
    if max_len < 20:
        max_len = 20
    
    # Рисуем верхнюю границу
    print("+" + "-" * 12 + "+" + "-" * 8 + "+" + "-" * (max_len + 2) + "+")
    print(f"|    Дата    | Оценка | Текст{' ' * (max_len - 5)} |")
    print("+" + "-" * 12 + "+" + "-" * 8 + "+" + "-" * (max_len + 2) + "+")
    
    total = 0
    for date, rating, text in records:
        print(f"| {date} |   {rating}    | {text:<{max_len}} |")
        total = total + rating
    
    print("+" + "-" * 12 + "+" + "-" * 8 + "+" + "-" * (max_len + 2) + "+")
    
    sred = total / len(records)
    print(f"\nВсего записей: {len(records)}")
    print(f"Средняя оценка: {sred:.2f}")

# Очистка журнала
def clear_journal():
    if data_file.exists():
        data_file.unlink()
    data_file.touch()
    print("\nЖурнал очищен!")

# Главное меню
def main():
    while True:
        print("\n" + "=" * 40)
        print("        ЖУРНАЛ НАБЛЮДЕНИЙ")
        print("=" * 40)
        print("\nВыберите действие:")
        print("1. Добавить запись")
        print("2. Показать все записи")
        print("3. Очистить журнал")
        print("4. Выход")
        
        vibor = input("\nВаш выбор: ").strip()
        
        if vibor == "1":
            add_record()
        elif vibor == "2":
            show_records()
        elif vibor == "3":
            clear_journal()
        elif vibor == "4":
            print("\nДо свидания!")
            break
        else:
            print("\nОшибка! Введите 1, 2, 3 или 4")

if __name__ == "__main__":
    main()

