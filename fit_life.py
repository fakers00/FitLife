WATER_PER_KG = 30
ML_IN_LITERS = 1000

print("Привет, это твой фитнес трекер!")

print("Пожалуйста введи свое Имя")
user_name = (input())

print(f"Отлично,{user_name}, теперь укажи сколько тебе полных лет")
user_age = int(input())

print("Какой у тебя вес в кг")
user_weight = float(input().replace(',', '.'))

print("Отлично, а теперь укажи свой рост в метрах через точку (пример 1.75)")
user_height = float(input().replace(',', '.'))

bmi = user_weight / (user_height ** 2)  # расчет индекса массы тела

water_ml = user_weight * WATER_PER_KG  # норма воды
water_l = water_ml / ML_IN_LITERS

print(f"Отчет для пользователя {user_name} {user_age} г.")
print(f"Твой ИМТ состваляет {bmi:.1f}")
print(f"Необходимое кол-во воды {water_l} л.")
print("Расчет окончен. Будьте здоровы!")
