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
    if name.strip()=="":
        raise ValueError("Имя контакта не может быть пустым")

    found = False

    for contact in contacts:
        if contact["имя"] == name:
            found = True
            print(contact)

    if not found:
        print("Контакт не найден")


def search_by_number(contacts, number):
    """Ищет контакты по номеру телефона."""
    if not number.isdigit():
        raise ValueError("Номер должен состоять только из цифр")

    found = False

    for contact in contacts:
        for telef in contact["телефоны"]:
            if telef["номер"] == number:
                found = True
                print(contact)

    if not found:
        print("Номер телефона не найден")


def add_contact(contacts, name, opis, number):
    """Проверяет данные и добавляет новый контакт."""
    if not name.strip() or not opis.strip() or not number.strip():
        raise ValueError("Все поля должны быть заполнены")

    if not number.isdigit():
        raise ValueError("Номер должен состоять только из цифр")

    new_contact = {
        "имя": name,
        "телефоны":
            [
                {
                    "описание": opis,
                    "номер": number}
            ]
    }
    for a in contacts:
        if a["имя"] == name:
            www = {
                "описание": opis,
                "номер": number
            }

            a["телефоны"].append(www)
            save_contacts(contacts)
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


def delete_phone(contacts, name, opis):
    """Удаляет телефон по имени контакта и описанию телефона."""
    if not name.strip() or not opis.strip():
        raise ValueError("Имя и описание не могут быть пустыми")

    found = False

    for contact in contacts:
        if contact["имя"] == name:
            for telef in contact["телефоны"][:]:
                if telef["описание"] == opis:
                    contact["телефоны"].remove(telef)
                    found = True
                    break

    if found:
        save_contacts(contacts)
        print("Телефон удалён!")
    else:
        print("Телефон не найден")
def spiscont(contacts):
    """jdsdf"""
    for contact in contacts:
        print(contact)

def main():
    """qdksklaek"""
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
        print("6- Вывести список контактов")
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
                opis = input("Введите описание телефона: ")
                number = input("Введите номер телефона: ")

                add_contact(contacts, name, opis, number)

            elif choice == "4":
                name = input("Введите имя контакта: ")
                delete_contact(contacts, name)

            elif choice == "5":
                name = input("Введите имя контакта: ")
                opis = input("Введите описание телефона: ")

                delete_phone(contacts, name, opis)

            elif choice == "0":
                save_contacts(contacts)
                print("Программа завершена.")
                break
            elif choice == "6":
                spiscont(contacts)


            else:
                print("Такого пункта меню нет")

        except ValueError as error:
            print(f"Ошибка: {error}")


main()
