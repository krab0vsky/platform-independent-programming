# Лабораторная работа №3

from pathlib import Path
from datetime import datetime
import json

# Папка и файл для заметок
data_folder = Path(__file__).parent / "data"
data_file = data_folder / "notes.json"

# Создаем папку если ее нет
data_folder.mkdir(exist_ok=True)

# Загрузка заметок из файла
def load_notes():
    if not data_file.exists():
        return []
    try:
        with open(data_file, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

# Сохранение заметок в файл
def save_notes(notes):
    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=2)

# Создание новой заметки
def add_note():
    print("\n--- Новая заметка ---")
    
    title = input("Введите заголовок: ").strip()
    if title == "":
        title = "Без заголовка"
    
    text = input("Введите текст заметки: ").strip()
    if text == "":
        text = "Без текста"
    
    # Текущая дата и время
    now = datetime.now()
    date_str = now.strftime("%d.%m.%Y")
    time_str = now.strftime("%H:%M:%S")
    full_datetime = now.strftime("%d.%m.%Y %H:%M:%S")
    
    # Создаем заметку
    note = {
        "id": len(load_notes()) + 1,
        "date": date_str,
        "time": time_str,
        "datetime": full_datetime,
        "title": title,
        "text": text
    }
    
    notes = load_notes()
    notes.append(note)
    save_notes(notes)
    
    print(f"\nЗаметка добавлена! Дата: {full_datetime}")

# Показать все заметки
def show_all():
    print("\n--- Все заметки ---")
    
    notes = load_notes()
    
    if len(notes) == 0:
        print("Заметок пока нет")
        return
    
    print(f"\nВсего заметок: {len(notes)}\n")
    print("=" * 60)
    
    for note in notes:
        print(f"[{note['id']}] {note['datetime']}")
        print(f"Заголовок: {note['title']}")
        print(f"Текст: {note['text']}")
        print("-" * 60)

# Поиск по дате
def search_by_date():
    print("\n--- Поиск по дате ---")
    
    date_str = input("Введите дату (ДД.ММ.ГГГГ): ").strip()
    
    # Проверка формата даты
    try:
        datetime.strptime(date_str, "%d.%m.%Y")
    except:
        print("Ошибка! Неправильный формат даты. Нужно: ДД.ММ.ГГГГ")
        return
    
    notes = load_notes()
    
    found = []
    for note in notes:
        if note["date"] == date_str:
            found.append(note)
    
    if len(found) == 0:
        print(f"\nЗаметок на {date_str} не найдено")
        return
    
    print(f"\nНайдено заметок: {len(found)}\n")
    print("=" * 60)
    
    for note in found:
        print(f"[{note['id']}] {note['time']}")
        print(f"Заголовок: {note['title']}")
        print(f"Текст: {note['text']}")
        print("-" * 60)

# Главное меню
def main():
    while True:
        print("\n" + "=" * 40)
        print("        ДНЕВНИК ЗАМЕТОК")
        print("=" * 40)
        print("\nВыберите действие:")
        print("1. Создать заметку")
        print("2. Показать все заметки")
        print("3. Найти заметку по дате")
        print("4. Выход")
        
        vibor = input("\nВаш выбор: ").strip()
        
        if vibor == "1":
            add_note()
        elif vibor == "2":
            show_all()
        elif vibor == "3":
            search_by_date()
        elif vibor == "4":
            print("\nДо свидания!")
            break
        else:
            print("\nОшибка! Введите 1, 2, 3 или 4")

if __name__ == "__main__":
    main()
