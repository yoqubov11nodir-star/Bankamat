import json
import os
import time

NEW_FILE = "cards.json"

def load_data():
    try:
        with open(NEW_FILE, "r") as f:
            return json.load(f)
    except:
        print("Karta bazasi topilmadi")
        return {}

def save_data(data):
    with open(NEW_FILE, "w") as f:
        json.dump(data, f, indent=4)

def clear_screen():
    time.sleep(0.5)
    os.system('cls')

def start():
    data = load_data()

    karta = input("Karta 16 xonali seriyasini kiriting: ").strip()
    if karta not in data:
        print("Uzr, bunaqa karta mavjud emas.")
        return

    card = data[karta]
    if card.get("blocked", False):
        print("Bu karta bloklangan.")
        return

    for i in range(3):
        parol = input("Parolni kiriting: ").strip()
        if parol == card["password"]:
            print(f"Xush kelibsiz, {card['owner']}")
            time.sleep(2)
            break
        else:
            print(f"Noto'g'ri parol! Qolgan urinishlar: {2 - i}")
    else:
        print("Karta bloklandi.")
        card["blocked"] = True
        save_data(data)
        return

    while True:
        clear_screen()
        print("""
======== MENYU ========
1. Balansni ko'rish
2. Balansga pul qo'shish
3. Balansdan pul yechish
4. Parolni o'zgartirish
5. SMS xizmatini yoqish
6. SMS xizmatini o'chirish
0. Chiqish
========================
""")
        choise = input("Tanlang: ").strip()

        if choise == "1":
            print(f"Balansingiz: {card['balance']} so'm")

        elif choise == "2":
            summa = int(input("Qo'shmoqchi bo'lgan summani kiriting: "))
            card["balance"] += summa
            print(f"Balansingiz yangilandi: {card['balance']} so'm")

        elif choise == "3":
            summa = int(input("Yechmoqchi bo'lgan summani kiriting: "))
            komissiya = summa * 0.01
            overall = summa + komissiya

            if card["balance"] >= overall:
                card["balance"] -= overall
                print(f"{summa} so'm yechildi (1% komissiya {int(komissiya)} so'm).")
                print(f"Qolgan balans: {int(card['balance'])} so'm")
            else:
                print("Balansingizda yetarli mablag' yo'q.")

        elif choise == "4":
            old_password = input("Eski parolni kiriting: ")
            if old_password == card["password"]:
                new_password = input("Yangi parolni kiriting: ")
                card["password"] = new_password
                print("Parol o'zgartirildi.")
            else:
                print("Eski parol noto'g'ri.")

        elif choise == "5":
            if card["sms_service"]:
                print("SMS xizmati allaqachon yoqilgan.")
            else:
                card["sms_service"] = True
                print("SMS xizmati yoqildi.")

        elif choise == "6":
            if not card["sms_service"]:
                print("SMS xizmati allaqachon o'chirilgan.")
            else:
                card["sms_service"] = False
                print("SMS xizmati o'chirildi.")

        elif choise == "0":
            print("Chiqish amalga oshirildi.")
            break

        else:
            print("Noto'g'ri tanlov.")

        save_data(data)

        input("\nDavom etish uchun Enter tugmasini bosing...")

start()
