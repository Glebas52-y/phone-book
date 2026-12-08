"""Программа для работы с телефонным справочником."""

import json


def load_contacts():
    """Загружает контакты из файла contacts.json.
    Если файл не найден, возвращает пустой список."""
    try:
        with open("contacts.json", "r", encoding="utf-8") as file:
            contacts = json.load(file)
    except FileNotFoundError:
        contacts = []
    except json.JSONDecodeError as error:
        raise ValueError("Ошибка чтения файла JSON") from error

    return contacts


def save_contacts(contacts):
    """Сохраняет список контактов в файл contacts.json."""
    with open("contacts.json", "w", encoding="utf-8") as file:
        json.dump(contacts, file, ensure_ascii=False, indent=4)


def search_by_name(contacts, name):
    """Ищет и выводит контакты с указанным именем."""
    if name.strip() == "":
        raise ValueError("Имя контакта не может быть пустым")

    found = False

    for contact in contacts:
        if contact["имя"].lower() == name.strip().lower():
            found = True
            print_contact(contact)

    if not found:
        print("Контакт не найден")


def search_by_number(contacts, number):
    """Ищет контакты по номеру телефона."""
    if not number.isdigit():
        raise ValueError("Номер должен состоять только из цифр")

    found = False

    for contact in contacts:
        for phone in contact["телефоны"]:
            if phone["номер"] == number:
                found = True
                print_contact(contact)

    if not found:
        print("Номер телефона не найден")


def add_contact(contacts, name, description, number):
    """Проверяет данные и добавляет новый контакт."""
    if not name.strip() or not description.strip() or not number.strip():
        raise ValueError("Все поля должны быть заполнены")

    if not number.isdigit():
        raise ValueError("Номер должен состоять только из цифр")

    new_contact = {
        "имя": name,
        "телефоны": [
            {
                "описание": description,
                "номер": number,
            }
        ],
    }

    for contact in contacts:
        if contact["имя"] == name:
            new_phone = {
                "описание": description,
                "номер": number,
            }
            contact["телефоны"].append(new_phone)
            save_contacts(contacts)
            print("Номер добавлен к существующему контакту")
            return

    contacts.append(new_contact)
    save_contacts(contacts)

    print("Контакт добавлен!")


def delete_contact(contacts, name):
    """Удаляет все контакты с указанным именем."""
    if name.strip() == "":
        raise ValueError("Имя контакта не может быть пустым")

    found = False

    for contact in contacts[:]:
        if contact["имя"] == name:
            contacts.remove(contact)
            found = True

    if found:
        save_contacts(contacts)
        print("Контакт удалён!")
    else:
        print("Контакт не найден")


def delete_phone(contacts, name, description):
    """Удаляет телефон по имени контакта и описанию телефона."""
    if not name.strip() or not description.strip():
        raise ValueError("Имя и описание не могут быть пустыми")

    found = False

    for contact in contacts:
        if contact["имя"] == name:
            for phone in contact["телефоны"][:]:
                if phone["описание"] == description:
                    contact["телефоны"].remove(phone)
                    found = True
                    break

    if found:
        save_contacts(contacts)
        print("Телефон удалён!")
    else:
        print("Телефон не найден")

def print_contact(contact):
    """Красиво выводит контакт и его номера."""
    print(f"\nИмя: {contact['имя']}")
    if not contact["телефоны"]:
        print("  Телефоны: нет")
    else:
        for phone in contact["телефоны"]:
            print(f"  - {phone['описание']}: {phone['номер']}")

def show_contacts(contacts):
    """Выводит список всех контактов."""
    if not contacts:
        print("Список контактов пуст")
        return
    for contact in contacts:
        print_contact(contact)


def main():
    """Запускает главное меню телефонного справочника."""
    try:
        contacts = load_contacts()
    except ValueError as error:
        print(f"Ошибка: {error}")
        contacts = []

    while True:
        print("\nТелефонный справочник")
        print("1 - Поиск контакта по номеру телефона")
        print("2 - Поиск контакта по имени")
        print("3 - Добавить контакт")
        print("4 - Удалить контакт по имени")
        print("5 - Удалить номер телефона")
        print("6 - Вывести список контактов")
        print("0 - Выход")

        choice = input("Выберите действие: ")

        try:
            if choice == "1":
                number = input("Введите номер телефона: ")
                search_by_number(contacts, number)

            elif choice == "2":
                name = input("Введите имя контакта: ")
                search_by_name(contacts, name)

            elif choice == "3":
                name = input("Введите имя контакта: ")
                description = input("Введите описание телефона: ")
                number = input("Введите номер телефона: ")
                add_contact(contacts, name, description, number)

            elif choice == "4":
                name = input("Введите имя контакта: ")
                delete_contact(contacts, name)

            elif choice == "5":
                name = input("Введите имя контакта: ")
                description = input("Введите описание телефона: ")
                delete_phone(contacts, name, description)

            elif choice == "0":
                save_contacts(contacts)
                print("Программа завершена.")
                break

            elif choice == "6":
                show_contacts(contacts)

            else:
                print("Такого пункта меню нет")

        except ValueError as error:
            print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
